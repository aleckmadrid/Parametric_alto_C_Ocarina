# Test baseline, night run 2026-12-08

Time: Tue Dec  8 00:18:21 CST 2026
Blender and extension suites not run (Blender in use by another agent).

| Suite | Command | Ran | Failed | Errors | Skipped | Wall s |
|---|---|---|---|---|---|---|
| Kernel | (cd kernel && ../.venv/bin/python -m unittest discover -s .) | 164 | 0 | 0 | 0 | 13 |
| Plain | .venv/bin/python -m unittest discover -s tests | 150 | 0 | 0 | 0 | 17 |
| Study | .venv/bin/python -m unittest discover -s Analizes_ocarinas/ECAN3_experimental/tools | 3 | 0 | 0 | 0 | 1 |

All three ended with "OK". No failing or erroring tests.
