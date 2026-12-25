import argparse
import hashlib
import importlib.util
import io
import itertools
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('release_matrix', Path(__file__).with_name('release_matrix.py'))
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)


class ReleaseMatrixTest(unittest.TestCase):
    def setUp(self):
        self.previous = Path.cwd()
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        os.chdir(self.temp.name)
        self.addCleanup(os.chdir, self.previous)
        for name in ('.goreleaser.yaml', '.goreleaser.simple.yaml'):
            shutil.copyfile(ROOT / name, name)
        Path('backend/cmd/server').mkdir(parents=True)
        release.VERSION_FILE.write_text('9.8.7\n')

    def fixture_artifacts(self, simple=False):
        directory = Path('release-input')
        directory.mkdir()
        for target in release.targets(simple):
            name = release.archive_name('9.8.7', target)
            archive = directory / name
            if target['goos'] == 'linux':
                with tarfile.open(archive, 'w:gz') as out:
                    info = tarfile.TarInfo('sub2api')
                    info.size = 7
                    info.mode = 0o755
                    out.addfile(info, io.BytesIO(b'fixture'))
            else:
                archive.write_bytes(b'fixture archive')
            metadata = {'version': '9.8.7', 'sha': 'a' * 40, 'target': target,
                        'archive': name, 'sha256': release.sha256(archive)}
            (directory / f"manifest-{target['goos']}-{target['goarch']}.json").write_text(json.dumps(metadata))
        return argparse.Namespace(input='release-input', version='9.8.7', sha='a' * 40, simple=simple, output='contexts')

    def test_full_and_simple_matrix_match_existing_targets(self):
        full = release.targets()
        self.assertEqual(len(full), 5)
        self.assertNotIn({'goos': 'windows', 'goarch': 'arm64'}, full)
        self.assertEqual(release.targets(True), [{'goos': 'linux', 'goarch': 'amd64'}])

    def test_leaf_keeps_packaging_and_selects_only_one_target(self):
        original = release.config()
        release.generate_config(argparse.Namespace(mode='build', simple=False, goos='darwin', goarch='arm64', output='leaf.yaml'))
        leaf = yaml.safe_load(Path('leaf.yaml').read_text())
        self.assertEqual(leaf['builds'][0]['goos'], ['darwin'])
        self.assertEqual(leaf['builds'][0]['goarch'], ['arm64'])
        self.assertEqual(leaf['builds'][0]['ignore'], [])
        self.assertEqual(leaf['archives'], original['archives'])
        self.assertEqual(leaf['release'], original['release'])
        self.assertFalse(leaf['dockers'])
        self.assertIn('{{ .Env.RELEASE_DATE }}', '\n'.join(leaf['builds'][0]['ldflags']))

    def test_publication_config_has_no_compilation_or_docker_work(self):
        for simple in (False, True):
            with self.subTest(simple=simple):
                original = release.config(simple)
                release.generate_config(argparse.Namespace(mode='publish', simple=simple, output='publisher.yaml'))
                data = yaml.safe_load(Path('publisher.yaml').read_text())
                self.assertTrue(data['builds'][0]['skip'])
                self.assertFalse(data['archives'])
                self.assertFalse(data['dockers'])
                self.assertEqual(data['release']['header'], original['release']['header'])
                self.assertEqual(data['release']['footer'], original['release']['footer'])
                if simple:
                    self.assertTrue(data['checksum']['disable'])
                    self.assertTrue(data['release']['skip_upload'])
                else:
                    self.assertEqual(data['checksum']['extra_files'], data['release']['extra_files'])

    def test_collect_and_verify_hash_and_source_binding(self):
        args = self.fixture_artifacts()
        release.verify(args)
        file = next(Path(args.input).glob('*.tar.gz'))
        file.write_bytes(b'corrupted')
        with self.assertRaisesRegex(ValueError, 'checksum mismatch'):
            release.verify(args)

    def test_missing_extra_and_wrong_commit_artifacts_are_rejected(self):
        args = self.fixture_artifacts(True)
        args.sha = 'b' * 40
        with self.assertRaises(ValueError):
            release.verify(args)
        args.sha = 'a' * 40
        Path('release-input/unexpected').write_text('not an asset')
        with self.assertRaises(ValueError):
            release.verify(args)
        Path('release-input/unexpected').unlink()
        next(Path('release-input').glob('*.tar.gz')).unlink()
        with self.assertRaises(FileNotFoundError):
            release.verify(args)

    def test_linux_context_preserves_binary_executable_mode(self):
        args = self.fixture_artifacts()
        Path('Dockerfile.goreleaser').write_text('FROM scratch\nCOPY sub2api /sub2api\n')
        Path('deploy').mkdir()
        Path('deploy/docker-entrypoint.sh').write_text('#!/bin/sh\nexec /app/sub2api\n')
        Path('backend/resources').mkdir()
        Path('backend/resources/data').write_text('fixture')
        release.contexts(args)
        for arch in ('amd64', 'arm64'):
            binary = Path('contexts') / arch / 'sub2api'
            self.assertEqual(binary.read_bytes(), b'fixture')
            self.assertEqual(binary.stat().st_mode & 0o777, 0o755)

    def test_tag_push_requires_committed_version_to_match_tag(self):
        release.VERSION_FILE.write_text('9.8.6\n')
        args = argparse.Namespace(ref='v9.8.7', dry_run=False, simple=False, fork=False)
        with patch.object(subprocess, 'check_output', return_value='a' * 40 + '\n'):
            with self.assertRaisesRegex(ValueError, "is '9.8.6', expected '9.8.7'"):
                release.plan(args)

    def test_plan_requires_a_tag_for_publication(self):
        args = argparse.Namespace(ref='main', dry_run=False, simple=False, fork=False)
        with patch.object(subprocess, 'check_output', return_value='a' * 40 + '\n'):
            with self.assertRaisesRegex(ValueError, 'version tag'):
                release.plan(args)
        args.ref = 'v9.8.7'
        with patch.object(subprocess, 'check_output', side_effect=['a' * 40 + '\n', 'b' * 40 + '\n']):
            with self.assertRaisesRegex(ValueError, 'does not match'):
                release.plan(args)

    def fork_repo(self):
        # Only local Git fixtures: upstream and origin/stable have different VERSION files.
        release.git('init', '-q', '-b', 'main')
        release.git('config', 'user.name', 'Test')
        release.git('config', 'user.email', 'release@example.invalid')
        release.git('config', 'commit.gpgSign', 'false')
        release.git('config', 'tag.gpgSign', 'false')
        release.git('add', str(release.VERSION_FILE))
        release.git('commit', '-qm', 'upstream')
        release.git('tag', 'v9.8.7')
        release.git('switch', '-qc', 'stable')
        release.VERSION_FILE.write_text('9.8.7-fork.1\n')
        release.git('commit', '-qam', 'fork')
        release.git('update-ref', 'refs/remotes/origin/stable', 'HEAD')
        release.git('tag', 'v9.8.7-fork.1')
        release.git('tag', 'v9.8.7-fork.2')
        release.git('tag', '-a', 'v9.8.7-fork.3', '-m', 'release')
        upstream = patch.object(release, 'UPSTREAM', str(Path.cwd()))
        upstream.start()
        self.addCleanup(upstream.stop)

    def test_fork_tag_sets_build_version_without_moving_tag(self):
        self.fork_repo()
        args = argparse.Namespace(ref='v9.8.7-fork.3', dry_run=False, simple=False, fork=True)
        with patch.dict(os.environ, {'GITHUB_OUTPUT': 'outputs'}):
            release.plan(args)
        output = dict(line.split('=', 1) for line in Path('outputs').read_text().splitlines())
        self.assertEqual(output['tag'], args.ref)
        self.assertEqual(output['version'], '9.8.7-fork.3')
        self.assertEqual(release.VERSION_FILE.read_text(), '9.8.7-fork.3\n')
        self.assertEqual(release.git('show', f'{args.ref}:{release.VERSION_FILE}'), '9.8.7-fork.1')

    def test_first_fork_tag_builds_from_new_plain_upstream_version(self):
        self.fork_repo()
        release.VERSION_FILE.write_text('9.8.8\n')
        release.git('commit', '-qam', 'merged upstream bump')
        release.git('update-ref', 'refs/heads/main', 'HEAD')
        release.git('update-ref', 'refs/remotes/origin/stable', 'HEAD')
        release.git('tag', 'v9.8.8')
        release.git('tag', 'v9.8.8-fork.1')
        args = argparse.Namespace(ref='v9.8.8-fork.1', dry_run=False, simple=False, fork=True)
        with patch.dict(os.environ, {'GITHUB_OUTPUT': 'outputs'}):
            release.plan(args)
        self.assertEqual(release.VERSION_FILE.read_text(), '9.8.8-fork.1\n')

    def test_fork_tag_rejects_invalid_stale_skipped_and_wrong_base_revisions(self):
        self.fork_repo()
        for tag in ('v9.8.7', 'v9.8.7-fork.0', 'v9.8.7-fork.01', 'v9.8.7-fork.2'):
            with self.subTest(tag=tag):
                with self.assertRaises(ValueError):
                    release.check_fork(tag)
        release.git('tag', 'v9.8.8-fork.1')
        with self.assertRaisesRegex(ValueError, 'incompatible'):
            release.check_fork('v9.8.8-fork.1')
        release.git('tag', 'v9.8.7-fork.5')
        with self.assertRaisesRegex(ValueError, 'next fork revision'):
            release.check_fork('v9.8.7-fork.5')
        self.assertEqual(release.check_fork('v9.8.7-fork.3'), release.git('rev-parse', 'HEAD'))
        self.assertEqual(release.VERSION_FILE.read_text(), '9.8.7-fork.1\n')

    def test_new_revision_cannot_roll_back_published_code(self):
        self.fork_repo()
        release.git('switch', '-q', '--detach', 'main')
        release.git('tag', 'v9.8.7-fork.4')
        with self.assertRaises(subprocess.CalledProcessError):
            release.check_fork('v9.8.7-fork.4')

    def test_fork_tag_requires_stable_ancestry_and_matching_upstream(self):
        self.fork_repo()
        release.git('commit', '--allow-empty', '-qm', 'not on stable')
        release.git('tag', 'v9.8.7-fork.4')
        with self.assertRaisesRegex(ValueError, 'checkout does not match'):
            release.check_fork('v9.8.7-fork.3')
        with self.assertRaises(subprocess.CalledProcessError):
            release.check_fork('v9.8.7-fork.4')
        release.VERSION_FILE.write_text('9.8.8\n')
        release.git('commit', '-qam', 'inconsistent base')
        release.git('update-ref', 'refs/remotes/origin/stable', 'HEAD')
        release.git('tag', 'v9.8.8-fork.1')
        with self.assertRaisesRegex(ValueError, 'merged upstream'):
            release.check_fork('v9.8.8-fork.1')

    def test_only_new_fork_tags_publish_and_sync_stable(self):
        workflows = ROOT / '.github/workflows'
        self.assertFalse((workflows / 'stable-fork-release.yml').exists())
        workflow = yaml.load((workflows / 'release.yml').read_text(), Loader=yaml.BaseLoader)
        self.assertEqual(set(workflow['on']), {'push', 'workflow_dispatch'})
        self.assertEqual(workflow['on']['push'], {'tags': ['v[0-9]+.[0-9]+.[0-9]+-fork.[0-9]+']})
        self.assertIn("github.event_name != 'push'", workflow['env']['DRY_RUN'])
        self.assertIn("github.event_name == 'workflow_dispatch'", workflow['env']['SIMPLE_RELEASE'])
        self.assertIn('github.event.created && !github.event.deleted', workflow['jobs']['prepare']['if'])
        steps = workflow['jobs']['build-binaries']['steps']
        self.assertTrue(any(step.get('with', {}).get('name') == 'version-file'
                            and step['with']['path'] == 'backend/cmd/server/' for step in steps))
        sync = workflow['jobs']['sync-version-file']
        self.assertIn("github.event_name == 'push'", sync['if'])
        self.assertIn("needs.release.result == 'success'", sync['if'])
        self.assertEqual(sync['steps'][0]['with']['ref'], 'stable')

    def test_sync_only_updates_stable_once_and_never_overwrites_a_concurrent_bump(self):
        self.fork_repo()
        release.git('init', '-q', '--bare', 'origin.git')
        release.git('remote', 'add', 'origin', str(Path('origin.git').resolve()))
        workflow = yaml.safe_load((ROOT / '.github/workflows/release.yml').read_text())
        script = workflow['jobs']['sync-version-file']['steps'][-1]['run']
        sha = release.git('rev-parse', 'HEAD')
        env = {**os.environ, 'GIT_ALLOW_PROTOCOL': 'file', 'RELEASE_SHA': sha,
               'STABLE_VERSION': '9.8.7-fork.1', 'RELEASE_VERSION': '9.8.7-fork.3'}
        subprocess.run(['bash', '-c', script], env=env, check=True, capture_output=True)
        released = release.git('rev-parse', 'HEAD')
        self.assertNotEqual(released, sha)
        self.assertEqual(release.git('diff', '--name-only', sha, released), str(release.VERSION_FILE))
        self.assertEqual(release.git('--git-dir=origin.git', 'show', f'stable:{release.VERSION_FILE}'),
                         '9.8.7-fork.3')
        self.assertEqual(release.git('rev-parse', 'v9.8.7-fork.3^{commit}'), sha)
        for version in ('9.8.7-fork.3', '9.8.7-fork.2'):
            env['RELEASE_VERSION'] = version
            subprocess.run(['bash', '-c', script], env=env, check=True, capture_output=True)
            self.assertEqual(release.git('rev-parse', 'HEAD'), released)

    def test_dry_run_plan_resolves_matrix_without_a_new_tag(self):
        with patch.dict(os.environ, {'GITHUB_OUTPUT': 'outputs', 'GITHUB_REPOSITORY_OWNER': 'ExampleOwner'}), patch.object(subprocess, 'check_output', return_value='a' * 40 + '\n'):
            release.plan(argparse.Namespace(ref='feature/matrix', dry_run=True, simple=False))
        output = dict(line.split('=', 1) for line in Path('outputs').read_text().splitlines())
        self.assertEqual(output['dry_run'], 'true')
        self.assertEqual(output['owner_lower'], 'exampleowner')
        self.assertEqual(len(json.loads(output['matrix'])['include']), 5)

    def test_docker_commands_do_not_publish_during_dry_run(self):
        fake_bin = Path('bin')
        fake_bin.mkdir()
        docker = fake_bin / 'docker'
        docker.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$DOCKER_LOG"\n')
        docker.chmod(0o755)
        env = {**os.environ, 'PATH': str(fake_bin.resolve()) + os.pathsep + os.environ['PATH'],
               'DOCKER_LOG': str(Path('docker.log').resolve()), 'RUNNER_TEMP': self.temp.name,
               'RELEASE_VERSION': '9.8.7', 'RELEASE_SHA': 'a' * 40, 'GITHUB_REPOSITORY': 'ExampleOwner/sub2api',
               'DRY_RUN': 'true', 'SIMPLE_RELEASE': 'false', 'DOCKERHUB_USERNAME': 'skip'}
        subprocess.run(['bash', str(ROOT / '.github/release-tools/release-images.sh')], env=env, check=True)
        log = Path('docker.log').read_text()
        self.assertEqual(log.count('buildx build'), 2)
        self.assertIn('linux/arm64', log)
        self.assertNotIn('--push', log)
        self.assertNotIn('imagetools', log)
        self.assertNotIn('skip/sub2api', log)
        self.assertIn('ghcr.io/exampleowner/sub2api', log)


    def test_image_builds_overlap_and_failures_block_manifests(self):
        fake_bin = Path('bin')
        fake_bin.mkdir()
        docker = fake_bin / 'docker'
        docker.write_text(f'#!{sys.executable}\n' + '''import os
from pathlib import Path
import sys
import time

root = Path(os.environ['BUILD_MARKERS'])
if sys.argv[1:3] == ['buildx', 'build']:
    arch = sys.argv[sys.argv.index('--platform') + 1].split('/')[1]
    (root / (arch + '.started')).touch()
    deadline = time.monotonic() + 5
    while not all((root / (item + '.started')).exists() for item in ('amd64', 'arm64')):
        if time.monotonic() >= deadline:
            sys.exit(24)
        time.sleep(0.01)
    if arch == os.environ['FAIL_ARCH']:
        sys.exit(23)
    time.sleep(0.1)
    (root / (arch + '.finished')).touch()
else:
    assert all((root / (item + '.finished')).exists() for item in ('amd64', 'arm64'))
    (root / 'manifest').touch()
''')
        docker.chmod(0o755)
        for failed_arch in ('', 'amd64', 'arm64'):
            with self.subTest(failed_arch=failed_arch):
                markers = Path('case-' + (failed_arch or 'success')).resolve()
                markers.mkdir()
                env = {**os.environ, 'PATH': str(fake_bin.resolve()) + os.pathsep + os.environ['PATH'],
                       'BUILD_MARKERS': str(markers), 'FAIL_ARCH': failed_arch, 'RUNNER_TEMP': self.temp.name,
                       'RELEASE_VERSION': '9.8.7', 'RELEASE_SHA': 'a' * 40, 'GITHUB_REPOSITORY': 'ExampleOwner/sub2api',
                       'DRY_RUN': 'false', 'SIMPLE_RELEASE': 'false', 'DOCKERHUB_USERNAME': 'skip'}
                result = subprocess.run(['bash', str(ROOT / '.github/release-tools/release-images.sh')], env=env, timeout=10)
                self.assertEqual(result.returncode, 23 if failed_arch else 0)
                self.assertEqual((markers / 'manifest').exists(), not failed_arch)
                for arch in ('amd64', 'arm64'):
                    self.assertTrue((markers / (arch + '.started')).exists())
                    self.assertEqual((markers / (arch + '.finished')).exists(), arch != failed_arch)

    def test_published_full_and_simple_image_tags(self):
        fake_bin = Path('bin')
        fake_bin.mkdir()
        docker = fake_bin / 'docker'
        docker.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$DOCKER_LOG"\n')
        docker.chmod(0o755)
        for simple in (False, True):
            with self.subTest(simple=simple):
                log_path = Path(f'docker-{simple}.log').resolve()
                env = {**os.environ, 'PATH': str(fake_bin.resolve()) + os.pathsep + os.environ['PATH'],
                       'DOCKER_LOG': str(log_path), 'RUNNER_TEMP': self.temp.name,
                       'RELEASE_VERSION': '9.8.7', 'RELEASE_SHA': 'a' * 40, 'GITHUB_REPOSITORY': 'ExampleOwner/sub2api',
                       'DRY_RUN': 'false', 'SIMPLE_RELEASE': str(simple).lower(), 'DOCKERHUB_USERNAME': 'fixturehub'}
                subprocess.run(['bash', str(ROOT / '.github/release-tools/release-images.sh')], env=env, check=True)
                log = log_path.read_text()
                self.assertIn('--push', log)
                self.assertEqual(log.count('buildx build'), 1 if simple else 2)
                if simple:
                    self.assertNotIn('fixturehub', log)
                    self.assertNotIn('imagetools', log)
                    self.assertIn('ghcr.io/exampleowner/sub2api:latest', log)
                else:
                    self.assertEqual(log.count('imagetools create'), 2)
                    self.assertIn('fixturehub/sub2api:9.8', log)
                    self.assertIn('ghcr.io/exampleowner/sub2api:9', log)



    def test_custom_fork_image_preserves_path_and_rolling_tag_setting(self):
        fake_bin = Path('bin')
        fake_bin.mkdir()
        docker = fake_bin / 'docker'
        docker.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$DOCKER_LOG"\n')
        docker.chmod(0o755)
        for simple, rolling in itertools.product((False, True), ('true', 'false')):
            with self.subTest(simple=simple, rolling=rolling):
                log_path = Path(f'fork-{simple}-{rolling}.log').resolve()
                env = {**os.environ, 'PATH': str(fake_bin.resolve()) + os.pathsep + os.environ['PATH'],
                       'DOCKER_LOG': str(log_path), 'RUNNER_TEMP': self.temp.name,
                       'RELEASE_VERSION': '9.8.7-fork.1', 'RELEASE_SHA': 'a' * 40,
                       'GITHUB_REPOSITORY': 'ExampleOwner/sub2api', 'DRY_RUN': 'false',
                       'SIMPLE_RELEASE': str(simple).lower(), 'DOCKERHUB_USERNAME': 'login-only',
                       'DOCKERHUB_IMAGE': 'custom-owner/custom-image', 'PUBLISH_ROLLING_TAGS': rolling}
                subprocess.run(['bash', str(ROOT / '.github/release-tools/release-images.sh')], env=env, check=True)
                log = log_path.read_text()
                self.assertIn('ghcr.io/exampleowner/sub2api:9.8.7-fork.1', log)
                self.assertEqual('--tag ghcr.io/exampleowner/sub2api:latest ' in log, rolling == 'true')
                for tag in ('9', '9.8'):
                    self.assertEqual(f'--tag ghcr.io/exampleowner/sub2api:{tag} ' in log,
                                     rolling == 'true' and not simple)
                self.assertNotIn('login-only', log)
                self.assertNotIn('custom-image/sub2api', log)
                if simple:
                    self.assertNotIn('custom-owner', log)
                else:
                    self.assertIn('--tag custom-owner/custom-image:9.8.7-fork.1 ', log)
                    for tag in ('latest', '9', '9.8'):
                        self.assertEqual(f'--tag custom-owner/custom-image:{tag} ' in log, rolling == 'true')

    def test_release_go_caches_share_modules_and_isolate_builds(self):
        workflow = yaml.safe_load((ROOT / '.github/workflows/release.yml').read_text())
        steps = workflow['jobs']['build-binaries']['steps']
        restores = {step['id']: step for step in steps if step.get('uses') == 'actions/cache/restore@v6'}
        modules = restores['go-modules']['with']
        build = restores['go-cache']['with']
        self.assertEqual(modules['path'], '~/go/pkg/mod')
        self.assertNotIn('matrix.', modules['key'])
        self.assertNotIn('outputs.sha', modules['key'])
        self.assertIn("hashFiles('backend/go.mod', 'backend/go.sum')", modules['key'])
        self.assertEqual(build['path'], '~/.cache/go-build')
        for key in (modules['key'], build['key'], *build['restore-keys'].splitlines()):
            self.assertIn('${{ steps.go-version.outputs.version }}', key)
        for key in (build['key'], *build['restore-keys'].splitlines()):
            self.assertIn('${{ matrix.goos }}-${{ matrix.goarch }}', key)
        self.assertIn('${{ needs.prepare.outputs.sha }}', build['key'])
        saves = [step for step in steps if step.get('uses') == 'actions/cache/save@v6']
        self.assertEqual(len(saves), 2)
        for save in saves:
            cache_id = 'go-modules' if save['with']['path'] == modules['path'] else 'go-cache'
            self.assertEqual(save['with']['path'], restores[cache_id]['with']['path'])
            self.assertEqual(save['with']['key'], '${{ steps.' + cache_id + '.outputs.cache-primary-key }}')
            self.assertIn(f"steps.{cache_id}.outputs.cache-hit != 'true'", save['if'])
            if cache_id == 'go-modules':
                self.assertIn("matrix.goos == 'linux' && matrix.goarch == 'amd64'", save['if'])

    def test_release_workflow_enables_rolling_tags_for_images_and_release_notes(self):
        workflow = yaml.safe_load((ROOT / '.github/workflows/release.yml').read_text())
        steps = {step.get('name'): step for step in workflow['jobs']['release']['steps']}
        for name in ('Build images and publish manifests', 'Publish existing archives and release notes'):
            with self.subTest(step=name):
                self.assertEqual(steps[name]['env']['PUBLISH_ROLLING_TAGS'], 'true')


if __name__ == '__main__':
    unittest.main()
