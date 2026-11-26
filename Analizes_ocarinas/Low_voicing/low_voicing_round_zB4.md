You are finishing the round-bowl work on a parametric 12-hole alto C ocarina (a Blender add-on). Work unattended: nobody is there to ask. Every choice this run meets is already made below, by the owner or as a stated default. Where something does not fit, follow "If something does not fit" and go on; do not wait for an answer.

This run follows `low_voicing_round_H7.md`, which is done: Part 1 built 11 bodies (`Round_h7_log.md`), Part 2 put the round bowl into the add-on on branch `claude/round-bowl-addon` (7 commits, `e25434ac` to `418f3d7a`; build notes section "Low voicing with the round bowl, into the add-on" in `prompts/addon-v1-notes.md`). Read both before any edit.

## What the owner decided (2026-11-26)

The H7 run left decisions 13 to 17 of the notes' list open. The owner answered them on 2026-11-26:

| Decision | The owner's answer | What it means here |
| --- | --- | --- |
| 13, 14: the left thumb hole and the bowl | "s3-zB4" | The left thumb hole moves 4 mm toward the bulb (`ds` −4, `dw` 0). The bowl is `s3-yH7`'s, unchanged, not widened. |
| 15: the window's sizing | "Keep 4.0 mm wall" | V0 stays 80 cm³ with the wall at the window as the throat. `window_throat_mm` stays an unused option; the t_eff bodies stay as records. |
| 16: option or rule | "Keep as option" | The variant `P4-bowl` stays off by default. Rule version 3 is the default; `rule_version` stays 3. |
| 17: into `main` | "Local commits only" | Commit on `claude/round-bowl-addon`. Never push, never open a pull request, never merge. |

Decided by this plan, not by the owner (say so wherever you record them):

- **Decision 18, the thin plastic over the windway's exit corners of rule version 3:** measure it and report it (Step 3). Change no rule, no cut and no check.
- **`ergo_rest_space` stopping at a thumb hole on the far wall:** leave the check as it is. It passes at −4 mm.
- **Blender 5.2:** make the add-on build on it (Step 2). The committed records stay Blender 5.1.2's.
- **The exFAT twins and the line endings** (below): leave both alone.

## This machine

The owner's Mac (Apple M4 Pro, macOS 15). The repository is on an exFAT volume: `/Volumes/Projects_SS/Parametric_alto_C_Ocarina`. If it sits elsewhere, read every path below relative to the repository's root.

- **Work only in** `.claude/worktrees/shell-edit-low-voicing-h7-a20bca` (branch `claude/round-bowl-addon`, HEAD `418f3d7a`, clean). The directory's name differs from the H7 plan's `round-bowl-addon`; the branch is the same.
- **Blender 5.1.2:** `~/Applications/Blender-5.1.2.app/Contents/MacOS/Blender`. Every committed record is from it. **Blender 5.2.0 LTS:** `/Applications/Blender.app/Contents/MacOS/Blender`, used only in Step 2.
- **Python outside Blender:** `~/.venvs/ocarina/bin/python` (3.12, numpy, scipy, trimesh, pillow, matplotlib). The system `python3` has no numpy: do not use it.
- Set for every command:

      export BLENDER=~/Applications/Blender-5.1.2.app/Contents/MacOS/Blender
      export OCARINA_PYTHON=~/.venvs/ocarina/bin/python
      export PYTHONIOENCODING=utf-8

  `tools/run_tests.py` reads `BLENDER`; without it, it looks for the Windows path and fails.
- **exFAT twins:** macOS writes a `._<name>` beside files. Git prints `error: non-monotonic index .git/objects/pack/._pack-….idx` on every command: noise from those twins, not damage. Do not delete anything inside `.git`. Never commit a `._*` file; any glob you write must skip names that start with `._`.
- **Line endings:** the main checkout and the experiment worktree show hundreds of files as modified. `git diff --ignore-cr-at-eol` is empty for them: it is CRLF from the Windows machine. Do not "fix", stage, restore or commit them. **Never `git add -A` or `git add .`:** add the files you changed by name.
- **At most three Blender builds at a time. Never kill Blender processes by name:** the owner may have Blender open.
- Write scripts with the Write tool, not a heredoc.

## Before any edit: the baseline

1. `git worktree list` and `git status` in the work tree. If the branch is not `claude/round-bowl-addon` at `418f3d7a`, or the tree is not clean (the `._*` twins aside), stop and report.
2. `git fetch` (read-only). If `origin/main` is not `0300e40` or `shell-edit-prototype` is not `927d33d2`, record what moved and go on: this run neither merges nor rebases, so a moved `main` changes nothing here.
3. `$OCARINA_PYTHON tools/run_tests.py`. Expected, from the H7 run: kernel 136 OK; plain 113 OK, 2 skipped; blender 71 OK, 1 skipped; extension 4 OK. Record the counts as they come out.
4. Regenerate Stages 1, 2 and 3 into a scratch folder outside the repository (`--out`, `--reports`; the README has the commands). They must equal the committed `addon_checks/` reports: every voicing hash, volume and check result; the STL files byte for byte against the scratch copy of a second run if the committed ones are not on disk. The 80 cm³ hash of rule version 3 is `312011ec9f0e`; `P4-bowl`'s is `bcdd90905c01`.

This is the reference for "nothing else moved".

## Step 1. The owner's pick into the variant

`ocarina_addon/presets/variants.toml`, `[P4-bowl]`: add

    thumb_offsets_mm = { L_thumb = [-4.0, 0.0] }

and rewrite the comment above the table: the left thumb hole's move and the sizing are decided (the owner's words and the date, from the table above); what is still not decided is only that the body is unprinted and has no η_w for its hash.

- `tests/test_round_bowl.py` asserts the variant has no `thumb_offsets_mm` ("the move is the owner's to set"). The owner has set it: assert the new value instead. That is a changed fact, not a loosened test. Keep the test that no offset is applied by default on a plain preset.
- `tests/blender/test_round_bowl.py`, `TestRoundBowl`: build the variant as it is, without passing the move again. Its assertions stay (gaps at least 1 mm, L 5.49 mm; the hash; the moved hole marked in the report).
- Build the chosen body under its own name: `geometry_check_variant.py -- P4-bowl 80 zb4`. It must equal the committed `P4-bowl-80-L4` record: hash `bcdd90905c01`, every volume within 0.0002 %, gaps 5.492 / 10.00 mm, every check with the same status; and its STL byte for byte the same as `addon_out/P4-bowl-80-L4/` if that folder is still on disk.
- Build once with the move switched off, `thumb_offsets_mm='{}'`: it must equal the committed `P4-bowl-80-yh7` record the same way. This proves the variant's bowl did not change.
- Keep the committed `P4-bowl-80-yh7`, `-L4`, `-teff4` and `-teffrim` reports and pictures as they are. Add `P4-bowl-80-zb4` beside them.

Commit: "Round bowl: the owner's pick s3-zB4 is the variant's thumb offset", with the comparison and the test counts in the message.

## Step 2. The add-on builds on Blender 5.2

`ocarina_addon/cavity_nodes.set_modifier_inputs` sets a Geometry Nodes modifier's inputs as `modifier[identifier] = value`. Blender 5.2 refuses that ("id properties not supported for this type") and wants `modifier.properties.inputs.<identifier>.value`. The experiment already carries the fix from outside (`Analizes_ocarinas/Low_voicing/machine_compat.py` on branch `claude/ocarina-low-voicing-dish-009b14`): try the add-on's own form, and on `TypeError` use the 5.2 form. Put exactly that into `set_modifier_inputs`. It is the only place in `ocarina_addon/`, `kernel/` and `tools/` that uses the old form; confirm with a search.

Proof:

- **On 5.1.2:** the four suites pass with Step 1's counts, and Stages 1 to 3 regenerate identical to the baseline.
- **On 5.2.0** (`BLENDER=/Applications/Blender.app/Contents/MacOS/Blender`, scratch output only): run the blender and extension suites, and build `P4 80` and `P4-bowl 80`. Compare with the 5.1.2 records: every check with the same status; plastic, capped air and cutter volume within 1.5e-6 cm³ (what the H7 run found between the two versions). Tests that compare an STL byte for byte with a 5.1.2 file may fail on 5.2 through float noise: report each as it came out and change none.
- If `/Applications/Blender.app` is missing or is not 5.2, do the 5.1.2 half, skip the 5.2 half, and say so.

README, "What you need": replace "Blender 5.2 cannot build a body" by what you measured (it builds; the committed records are 5.1.2's; which tests, if any, differ on 5.2). Write nothing you did not run.

Commit: "cavity_nodes: set modifier inputs on Blender 5.2 too".

## Step 3. The thin plastic over the windway's exit corners (measure only)

The H7 run found, in passing, that the rule's own window cut leaves 0.35 to 0.72 mm of plastic between its flare and the windway's roof at the exit corners (xw 0 to 3.2 mm) on the plain P4-80, and about 0.8 mm on `P4-bowl`. The wall check measures "away from the voicing" and does not see it.

- Write `tools/exit_corner_plastic.py` (system Python, trimesh, on an STL read back from disk): the thinnest plastic between the window cut and the windway's roof over xw 0 to 3.5 mm, and where it is.
- Run it on every Stage 2 body of the baseline's scratch folder and on `P4-bowl-80-zb4`. Put the table (body, thinnest, place) into the build notes.
- At xw 0.8, y −2.5 mm on the plain P4-80 the H7 run's ray probe met three surfaces within 0.06 mm. Cut one section there and say what it is: a sliver of plastic, a self-intersection, or a ray along an edge.
- Add one plain test that the script gives the known thickness on a small made-up mesh.
- **Change no rule, no cut, no windway and no check, and add no check to the stage reports.** Whether 0.35 mm is acceptable is the owner's, for after the run; update decision 18 in the notes with the table.

Commit: "Exit-corner plastic of rule version 3: measured, nothing changed".

## Step 4. The docs

- **`prompts/addon-v1-notes.md`:**
  - in the single list, mark decisions 13 to 17 as answered on 2026-11-26, each with the owner's words from the table above;
  - decision 18 with Step 3's table;
  - a short section "Round bowl, after the owner's decisions (2026-11-26)": Steps 1 to 3, the test counts before and after, the stage comparison, the Blender 5.2 comparison.
- **README, "Low voicing with the round bowl (an option, not a rule)":** the left thumb hole's move and the 4.0 mm sizing are decided; what is left is a print and its η_w. Still propose no print.
- **`params/alto_c_12hole.toml`:** no change unless a comment names a decision as open that is now answered.
- **The experiment worktree** (`.claude/worktrees/ocarina-low-voicing-dish-009b14`, do not commit there): append to `Handover_round_and_teardrop_voicings.md` a block "After the H7 round: the owner picks `s3-zB4` (2026-11-26)" with the four answers, and add this plan's name to its file list. Touch nothing else there.

Commit: "Round bowl: the owner's decisions of 2026-11-26 in the notes and the README".

## Step 5. The end state

- `$OCARINA_PYTHON tools/run_tests.py` on 5.1.2: all four suites. Regenerate Stages 1 to 3 once more: equal to the baseline.
- `git status`: nothing of yours uncommitted in the work tree; `git log shell-edit-prototype..HEAD` lists the H7 run's 7 commits and this run's 4.

## If something does not fit

| What happens | What you do |
| --- | --- |
| The baseline's counts or a stage report differ from the H7 run's | Record the difference as the baseline's, not yours, and go on against your own baseline. |
| A number of an existing body moves after one of your edits | Your edit did it. Fix it before the next step. If you cannot within the step, `git revert` that step's commit, say so, and go on with the next step. |
| `P4-bowl-80-zb4` differs from `P4-bowl-80-L4` by more than 0.0002 % in a volume or 0.0002 mm in a gap | Find the cause before committing Step 1. The variant's key and the override must give the same body. |
| A suite fails | Report it as it came out. Do not loosen, skip or delete a test or a check. |
| A build fails only `cavity_mode_computed` with "no Python with numpy and scipy was found" | `OCARINA_PYTHON` was not set for that command. Set it and build again. |
| A step needs a choice this plan does not make | Take the one that changes the least, mark it "the session's choice, not the owner's" in the notes, and list it in the final message. |

## Hard rules

- Edit and commit only on `claude/round-bowl-addon` in its work tree, one commit per step. **Never push, never open a pull request, never merge, never rebase,** never commit on another branch. The one edit outside is the handover block of Step 4, uncommitted.
- **Rule version 3 stays the default.** Every existing voicing hash, stage report and test result comes out as in the baseline. Prove it; do not assume it.
- **The bowl is `s3-yH7`'s.** Change none of its numbers. The round window is fixed (soft rating, tip radius 1.0, 62.83 mm²); the labium on the middle line is the rule's (20°, 0.4 mm edge). Never thinner than 1.32 mm; 4 mm under the bowl.
- **No prints, and propose none.** Do not predict tuning beyond direction; the kernel's pre-calibration numbers may be quoted as the kernel's.
- **Mark every departure on the record:** the moved thumb hole (an ergonomic change), the bowl's hash, a failed check.
- Bring no file of `Analizes_ocarinas/Low_voicing/` into the branch. The third-party photo and any picture containing it stay on this disk, uncommitted.
- Keep the earlier records. Add; do not rewrite.
- Write records in plain, direct English, with the owner's words quoted where you rely on them.

## The final message

- the four commits and the test counts, baseline against end;
- the stage comparison;
- `P4-bowl-80-zb4` against `P4-bowl-80-L4`, and the build with the move off against `P4-bowl-80-yh7`;
- what Blender 5.2 gave;
- the exit-corner table and what the section at xw 0.8, y −2.5 showed;
- every check or test that failed;
- every "session's choice";
- what is left to the owner: decision 18 (the exit-corner plastic); the first print of the bowl's stub, when the owner allows prints; pushing the branch.
