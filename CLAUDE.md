# Parametric alto C ocarina

A Blender add-on and an acoustic kernel that generate a 3D-printable 12-hole alto C ocarina (A4 to F6). Nothing has been printed or measured: every absolute number is pre-calibration, and every synthetic value is labelled synthetic.

Read [prompts/handover.md](prompts/handover.md) first: current state, next steps, the one list of open decisions.

## Environment (this Mac)

- Blender 5.2: `/opt/homebrew/bin/blender`. Python: `.venv/bin/python` (numpy, scipy; trimesh and scikit-image for the ECAN3 study tools, added 2026-12-06).
- The drive is exFAT: macOS writes `._*` side files (git-ignored) and git prints harmless "non-monotonic index" errors. Add `2>/dev/null` to git commands.
- zsh does not split unquoted variables; use `${=var}`.

Tests. `.venv/bin/python tools/run_tests.py` runs all five at the same time and prints one table (about 6 minutes since 2026-12-09; `--serial` runs them one after the other, about 22 minutes, the Blender suite about 19):

```bash
(cd kernel && ../.venv/bin/python -m unittest discover -s .)
.venv/bin/python -m unittest discover -s tests
.venv/bin/python -m unittest discover -s Analizes_ocarinas/ECAN3_experimental/tools
OCARINA_PYTHON=$PWD/.venv/bin/python blender -b --factory-startup --python-exit-code 1 --python tests/run_blender_tests.py
BLENDER=/opt/homebrew/bin/blender .venv/bin/python -m unittest discover -s tests/extension
```

Keep `--python-exit-code 1` on any Blender command whose exit status is read: without it Blender exits 0 when the script crashes.

## Where things go

| Folder | Holds | Rule |
|---|---|---|
| `kernel/` | Acoustic kernel, fitter, sizing; its tests beside it | Standard library only, no Blender imports |
| `ocarina_addon/` | The add-on; `presets/*.toml` hold every body as numbers | Only `kernel_bridge.py` imports the kernel |
| `params/` | The voicing rules and parameters | A rule change is dated in the file |
| `tools/` | Scripts run by hand: checks, packing, prototypes | A prototype moves into a preset once chosen, then the script goes |
| `tests/`, `tests/blender/`, `tests/extension/` | Plain, Blender and installed-extension suites | |
| `docs/NN-*.md` | Numbered write-ups, one topic each | A superseded doc gets a dated note at the top, not a rewrite |
| `docs/generated/` | Generated output and dated reviews | |
| `prompts/` | `handover.md` (current) and finished prompts and hand-overs | Finished ones carry a "history" note |
| `Analizes_ocarinas/` | Analyses of reference instruments and decision records | Finished; cited by the docs |
| `addon_out/` | Every build output | Git-ignored. Trial builds stay here |
| `addon_checks/`, `addon_renders/` | Build reports and pictures that are tracked | Only what a test reads or a document cites |
| `measurements/`, `calibration/` | Measurement files and fitted constants | Synthetic files say so in their name |

## Conventions

- **One pending list.** Open decisions live in `prompts/handover.md` section 4 only. Do not add "open questions" lists to other documents.
- **Trials.** A trial build gets an id `<preset>-<volume>-<suffix>` and stays in `addon_out/`. Commit its report to `addon_checks/` only when a document cites it or a test reads it. When a trial family is settled, record the finding in a doc and delete its outputs.
- **Removing a feature.** Remove the code, its tests, its option in the panel and the headless command, and its reports in one change. Leave a dated one-line note where a reader would look for it (README, the doc that introduced it).
- **Voicing hash.** A 12-character fingerprint of the window, windway and labium. A new hash is a voicing that has never been measured; say so. Anything that changes the built voicing belongs in the hash.
- **Expected failures** are declared in `checks_geo.expected_failure`, never by loosening a limit.
- **Shortcuts** are marked in code as `shortcut: <the limit>, <when to upgrade>`.
- **The body in work is a prefab**, made to settle the collar approach. More necks and bodies will follow: keep neck, collar and voicing code general, and do not call this body the final design.
- **Editable shapes are low-poly cages with subdivision.** Low poly is a modelling step only: export at subdivision level 3 or more, never a faceted print.
- **Blends handed to the owner:** neck up (+Z), finger holes to the front (−Y). The add-on's own frame differs and must be converted.
- **Dates are absolute** (2026-12-06), in documents and in code comments.
- **`CLAUDE.md` and `AGENTS.md` are the same file twice** (the drive cannot hold a link). Change both together.
- **Git.** Commit and push only when the owner asks. Work on a branch, not on `main`. No worktrees left inside the repository after a session.

## Writing for the owner

Plain language, short sentences, the result first. Say what was not checked and what is at risk. Explain a term the first time it appears (η_w is the window efficiency, k_hole the hole end correction; only a print can measure them).
