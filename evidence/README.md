# Evidence

## Local test outputs (in this folder)

- `pytest-all.txt`: complete local test suite (21 tests).
- `pytest-integration.txt`: integration marker run.
- `pytest-regression.txt`: regression marker run.
- `regression-failure-local.txt` and `regression-pass-local.txt`: local run showing that checking only `contains` fails the regression test, then passes after the `may_contain` check is restored.
- `local-demo-output.json`: sample component output for the selected allergen `peanut`.
- `local-groundnut-output.json`: the same menu checked with `groundnut`, which now blocks GH-002 (groundnut soup).

## Jenkins and Docker evidence

Jenkins (2.591, Windows 11 built-in node) builds this repository with the `Jenkinsfile`. Screenshots of these builds are included in the NILE submission ZIP.

| Build | Branch | Commit | Result |
|---|---|---|---|
| #5 | main | (initial commit only) | Failed: no Jenkinsfile on `main` yet |
| #6 | main | `dfb3888` (PR #2 merge) | Passed all stages, built and ran image `allergen-checker:0.1.0-6` |
| #7 to #9 | feature/regression-demo | `243fe57` (deliberate defect: checks only `contains`) | Failed at Unit tests on `test_may_contain_match_is_blocked`; packaging and Docker stages did not run |
| #10 | feature/regression-demo | `1412e84` (fix) | Passed, archived `allergen-checker-0.1.0-build-10.zip` |
| #12 | main | `246c763` (PR #3 merge) | Passed, archived `allergen-checker-0.1.0-build-12.zip` |
| #13 and #14 | claude/project-thread-ad11np | `d6c44de` (tests only, added after finding that `groundnut` was allowed for a peanut dish) | Failed at Unit tests: 5 failed, 13 passed; later stages did not run |
| #15 and #16 | claude/project-thread-ad11np | `247ae6d` (includes the fix, `2638996`) | Passed all stages, 21 tests |

The build of `main` after PR #5 is merged is shown in the NILE submission.

The Docker image was also listed with `docker images allergen-checker` and run with `docker run --rm allergen-checker:0.1.0-6 peanut`, which blocks GH-002 (`allergen_match`) and GH-003 (`information_unknown`) and allows GH-001.

After the fix, `docker run --rm allergen-checker:0.1.0-15 groundnut` also blocks GH-002 (`allergen_match`).
