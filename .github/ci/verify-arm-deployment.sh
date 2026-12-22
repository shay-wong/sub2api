#!/bin/bash
set -euo pipefail

repo="repos/$GITHUB_REPOSITORY"
title="ARM deployment $GITHUB_EVENT_NAME $GITHUB_REF $GITHUB_SHA"
probe_path=".github/workflows/arm-deployment-ci.yml"
deadline=$((SECONDS + 22 * 60))

while (( SECONDS < deadline )); do
  runs=$(gh api --method GET "$repo/actions/runs" \
    -f event="$GITHUB_EVENT_NAME" -f head_sha="$PROBE_HEAD_SHA" -F per_page=100)
  matches=$(jq -c --arg path "$probe_path" --arg title "$title" \
    --arg sha "$PROBE_HEAD_SHA" --arg event "$GITHUB_EVENT_NAME" '
    [.workflow_runs[] | select(
      (.path | split("@")[0]) == $path and .display_title == $title and
      .head_sha == $sha and .event == $event
    )]' <<< "$runs")
  if [[ $(jq 'length' <<< "$matches") == 1 && $(jq -r '.[0].status' <<< "$matches") == completed ]]; then
    break
  fi
  if [[ $(jq 'length' <<< "$matches") -gt 1 ]]; then
    echo "::error::Multiple ARM probes match this revision and event."
    exit 1
  fi
  sleep 15
done

if [[ "$(jq -r '.[0].status // ""' <<< "${matches:-[]}")" != completed ]]; then
  echo "::error::No completed ARM probe found for this revision and event."
  exit 1
fi

run_id=$(jq -er '.[0].id | numbers' <<< "$matches")
attempt=$(jq -er '.[0].run_attempt | numbers' <<< "$matches")
jobs=$(gh api "$repo/actions/runs/$run_id/attempts/$attempt/jobs?per_page=100")
arm=$(jq -ce '
  [.jobs[] | select(.name == "shell-arm" and .labels == ["macos-15"])] |
  select(length == 1) | .[0]' <<< "$jobs")
run_result=$(jq -r '.[0].conclusion' <<< "$matches")
if [[ "$run_result" == success ]] && jq -e '
  .status == "completed" and .conclusion == "success" and
  any(.steps[]; .name == "Check deployment scripts on ARM" and .conclusion == "success")
' <<< "$arm" >/dev/null; then
  echo "mode=arm" >> "$GITHUB_OUTPUT"
  exit 0
fi

if [[ "$run_result" == failure || "$run_result" == cancelled ]] && jq -e '
  .status == "completed" and .conclusion == "cancelled" and .runner_id == 0 and .steps == []
' <<< "$arm" >/dev/null; then
  check_id=$(jq -er '.check_run_url | split("/") | last | select(test("^[0-9]+$"))' <<< "$arm")
  annotations=$(gh api "$repo/check-runs/$check_id/annotations?per_page=100")
  if jq -e 'any(.[]; .annotation_level == "failure" and
    .message == "The job was not acquired by Runner of type hosted even after multiple attempts")
  ' <<< "$annotations" >/dev/null; then
    echo "::warning::GitHub could not allocate the ARM runner; checking deployment scripts on Intel."
    echo "mode=intel" >> "$GITHUB_OUTPUT"
    exit 0
  fi
fi

echo "::error::ARM deployment checks failed or were cancelled without proof of runner unavailability. Probe run: $run_id (attempt $attempt)."
exit 1
