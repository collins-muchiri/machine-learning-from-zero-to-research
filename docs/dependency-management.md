# Dependency management and CI lock

The source requirement files express supported version ranges for local development and installation across operating systems. CI uses a separately resolved, exact-version lock so that the Linux test environment does not drift between runs.

## Source requirement files

- requirements.txt contains documentation and site-build requirements.
- requirements-labs.txt contains the data-science and notebook runtime requirements.
- requirements-dev.txt adds test, lint and type-check tools.
- requirements-browser-tests.txt adds Playwright for browser testing.
- requirements-ci.in combines these inputs for the CI resolution.

Change the source requirement files first. Do not add an ad hoc transitive dependency directly to the lock without adding the appropriate source constraint.

## CI dependency lock

The repository commits requirements-ci-py312-linux.lock. It pins the resolved package versions for the Ubuntu Linux, CPython 3.12 CI environment and includes the test, notebook, documentation and browser-test tools.

Both CI jobs install this exact lock and run pip check before tests. The lock is specific to the CI target; it should not be treated as a universal Windows, macOS or other Python-version lock. Local developers on other platforms can install from the source requirement files, or generate a separate platform-specific lock.

The successful CI run also publishes a resolver-generated hash-bearing lock artifact. The committed text lock pins exact versions but omits hashes; the artifact is available from the relevant GitHub Actions run for package-integrity review.

## Updating the lock

Run the resolver on the same Ubuntu and Python 3.12 target used by CI:

```bash
python -m pip install "pip-tools>=7.4,<9.0"
pip-compile requirements-ci.in --resolver=backtracking --output-file=requirements-ci-py312-linux.lock
```

To generate a hash-bearing review artifact:

```bash
pip-compile requirements-ci.in --resolver=backtracking --generate-hashes --output-file=requirements-ci-py312-linux-with-hashes.lock
```

Review the full package diff before committing the updated lock. Run the complete CI workflow, including unit tests, notebooks, strict MkDocs build and responsive browser checks.

Do not hand-edit transitive versions to resolve conflicts. Update the source requirement constraints, regenerate the lock and explain material package upgrades in the pull request.
