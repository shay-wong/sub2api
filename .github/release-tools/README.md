# Release matrix

The release workflow builds the frontend once, then runs each configured Go target on its own Linux runner. `CGO_ENABLED=0` permits cross-compilation. The target matrix is read from `.goreleaser.yaml`, including its exclusions; the optional simple dry run selects Linux amd64 only.

Each build uses GoReleaser OSS in snapshot mode with the selected release version and one target. Archive naming, bundled files, Go flags and release templates remain in the existing GoReleaser configurations. Every archive is accompanied by its source commit, target, version and SHA256. The publishing job verifies the complete matrix before building images or publishing. It uses GoReleaser's `extra_files` support to publish existing archives and checksums, with builds disabled. No Pro license is needed.

Go module downloads are shared across targets using the runner OS, actual Go version and dependency-file hashes; only the Linux amd64 job saves this cache. Go build caches remain isolated by runner, actual Go version and target, refreshed on each source commit with fallback to the preceding compatible target cache. Save uses the original restore key, even if a build hook changes `go.sum`. Existing combined caches are no longer restored, so the first run starts cold. Matrix jobs upload uniquely named artifacts. The publishing job extracts only the regular Linux binary from each verified archive and restores its executable permission before constructing Docker contexts. QEMU remains limited to runtime-image instructions. DockerHub images are omitted when its credentials are absent; GHCR is always retained.

## Publish a fork release from stable

Push a **new** `vX.Y.Z-fork.N` tag on a commit already on `origin/stable` containing this workflow. A branch push runs CI without creating a tag or publishing. Plain upstream tags do not select this workflow. Start at `fork.1` for each upstream version, then use the first unused number in sequence. Failed tags still occupy their numbers. Do not move tags. Check existing revisions before tagging, for example:

```bash
git ls-remote --refs --tags origin 'refs/tags/v0.2.32-fork.*'
```

The tag determines the full build version; no separate revision bump is required. The tagged commit and `stable` must have the same version base as the tag and the merged upstream baseline (not the latest remote release). The matching upstream stable tag must exist. The workflow checks tag identity, ancestry and revision before building and again before publishing. Actual releases are serialized, always use the full matrix and do not consult the repository's `SIMPLE_RELEASE` variable.

`prepare` writes the tag without the leading `v` to `backend/cmd/server/VERSION`; every Go build downloads this file before embedding it. All jobs use the same source SHA and its release tools. After successful publication the bot commits only that file to `stable` if needed, without force-pushing or overwriting a concurrent version change. A failed release does not advance the file. The tag and GitHub source archives still contain the original commit: for manual source builds, set the file to the tag version before building or use `-ldflags "-X main.Version=X.Y.Z-fork.N"`.

The runtime images for amd64 and arm64 build and push concurrently on the publishing runner. The helper waits for both builds; if either fails, it exits unsuccessfully without publishing combined manifests or rolling tags. An architecture-specific version tag may already have been pushed by the other build. Simple mode still builds only amd64. Dry runs build both OCI archives concurrently without publishing.

Fork publishing keeps registry login and image destination separate: `DOCKERHUB_USERNAME` authenticates, while the workflow resolves `DOCKERHUB_NAME` into the full `DOCKERHUB_IMAGE` repository path. The image helper uses that path unchanged; direct callers without it retain the username/sub2api fallback. Fork releases (`X.Y.Z-fork.N`) publish version tags and update `latest`, major and minor tags in the configured repositories. The workflow enables rolling tags; direct helper callers can opt out with `PUBLISH_ROLLING_TAGS=false`.

## Validate without publication

Manual runs of this workflow are always dry runs. Select a ref containing the updated workflow:

```bash
gh workflow run release.yml --ref stable -f simple_release=false
```

A dry run builds all selected archives and both runtime images, verifies artifact provenance and produces the final checksum file. It exports images locally as OCI archives instead of pushing them. It skips registry logins, GitHub Release publication, DockerHub description updates, Telegram notifications and version sync. Test the simple path separately with `simple_release=true`.

Dry-run artifacts are available in the Actions run, including `release-dry-run-report`. Compare job start/end times, GoReleaser's build duration and cache restore results. Do not present an initial cold-cache run as a warmed-cache benchmark; publishing network time is not measured by dry runs.

Helper checks:

```bash
python -m pip install -r .github/release-tools/requirements-release.txt
python -m unittest discover -s .github/release-tools -p 'test_release_matrix.py'
bash -n .github/release-tools/release-images.sh
```
