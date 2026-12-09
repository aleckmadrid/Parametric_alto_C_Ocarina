# Low voicing and oval bowl implementation handover

Prepared on 2026-11-26 for a subsequent implementation session. This handover turns the code and acoustics review into an implementation sequence. The first priority is to make the existing low-voicing bowl usable by the calibration pipeline. Preserve its selected geometry while doing that. A true elliptical sound hole is a separate, later experiment.

The review changed no generator code. It ran the Python suites in two checkouts, ran the targeted bowl tests in Blender, and reproduced a calibration lookup mismatch with explicitly synthetic data. This document is the only deliverable added by the handover session.

## 1 Objective and boundaries

Implement a reliable path from a resolved low-voicing design to geometry, measurement templates, fitted constants, and a corrected instrument. Preserve the existing tuning tests and distinguish geometric validity, model consistency, and measured musical performance.

The intended result is:

1. A bowl variant selects calibration for the actual voicing being built.
2. Calibrated sizing works with the uneven wall and edited-shell iteration.
3. Changes to the pocket, nearby shell, hole layout, or acoustic convention cannot silently reuse incompatible calibration.
4. Sound-hole shape, the outer bowl, and placement have distinct responsibilities.
5. Validation checks local manufacturing geometry as well as volume and nominal dimensions.
6. Future physical measurements can describe pressure-dependent pitch and speaking range, with enough provenance to fit and test a model.

This handover does not select a new oval aperture, change the chosen bowl, authorize printing, or establish that the current instrument is tuned. The repository's supplied calibration is synthetic. The recorded owner decisions keep the bowl optional and work local.

## 2 Locate the implementation before editing

The project contains several worktrees. The current top-level checkout is not the checkout containing the integrated bowl implementation.

| Location under the project root | Branch at review | Purpose |
| --- | --- | --- |
| `.` | `shell-edit-prototype` | Main working checkout, rule version 3 and shell editing |
| `.claude/worktrees/low-voicing` | `low-voicing-experiment` | Earlier low-voicing experiments |
| `.claude/worktrees/ocarina-low-voicing-dish-009b14` | `claude/ocarina-low-voicing-dish-009b14` | Extensive dish and bowl trials, research notes, and owner decisions |
| `.claude/worktrees/shell-edit-low-voicing-h7-a20bca` | `claude/round-bowl-addon` | Integrated `P4-bowl` variant, bowl geometry, and tests |

Project root on the reviewed machine:

```text
/Volumes/Projects_SS/Parametric_alto_C_Ocarina
```

Observed commit IDs:

- Top-level checkout: `6ea07955945272a75f5ad2a2fb42dbf814f85c4f`.
- Integrated bowl worktree: `6a4cdf21e3a3685ca400d35e7ceb0dc42490bdc6`.

The bowl worktree was already dirty. Tests and findings refer to its working files, not just that commit. At handover preparation, tracked changes included `kernel/test_voicing.py`, `kernel/voicing.py`, `ocarina_addon/body.py`, `ocarina_addon/cavity_mode_solver.py`, `prompts/addon-v1-notes.md`, and `tests/test_cavity_mode.py`. There were also generated reports and renders. The top-level checkout contained an unrelated untracked `New Text Document.txt`.

Start with `git worktree list`, `git status --short`, and a scoped diff. Identify existing changes and work with them; do not reset, restore, clean, or stage unrelated work. If using a new isolated checkout, a branch from HEAD alone will omit the reviewed uncommitted changes. Account for those explicitly before comparing results. Recheck any applicable `AGENTS.md` instructions.

Use the integrated bowl worktree as the implementation baseline unless the user has since consolidated it elsewhere. Paths in the technical sections below are relative to that implementation checkout, except where another worktree is explicitly named.

## 3 Decisions to preserve

The latest decisions are recorded in the bowl worktree's `prompts/addon-v1-notes.md`, its `ocarina_addon/presets/variants.toml`, and the experiment worktree's `Analizes_ocarinas/Low_voicing/Handover_round_and_teardrop_voicings.md`, especially its final block dated 2026-11-26. Earlier chronological entries contain superseded alternatives.

| Subject | Recorded decision or current baseline |
| --- | --- |
| Default generator | Rule version 3 remains the default |
| Default placement | Normal voicing retains a +8 degree pipe and 30 degree port where prescribed by the presets |
| Low-voicing variant | Keep `P4-bowl` as an option |
| Selected bowl | Keep the flow and level far rim of `s3-yH7`, with far extent at xw 22 mm |
| Selected thumb move | `s3-zB4`: left thumb moves 4 mm toward the bulb; right thumb stays put |
| Bowl width after the move | Keep the selected bowl; do not widen it with the thumb move |
| Window sizing convention | Keep the 4.0 mm wall convention; effective-throat sizing stays an unused option |
| Nominal volume | Selected body remains 80 cm3 |
| Publication | Local work only; no push, merge, or pull request is authorized by this handover |
| Physical fabrication | Earlier experiment instructions defer prints; software work can proceed without printing |

The proposed API and schema details below are engineering recommendations, not previously approved owner preferences. Implement routine internal choices consistently with these constraints and document any substantive departure. Do not reopen settled appearance decisions merely to refactor calibration.

## 4 What is currently built

The selected `P4-bowl` variant has:

| Parameter | Value |
| --- | --- |
| Base cavity preset | P4 |
| Voice rating | soft |
| Nominal sound-hole length and width | 8.89 by approximately 9.048 mm |
| Nominal sound-hole area | 62.8401 mm2; approximately 62.83 mm2 measured on the mesh |
| Windway exit | 1.20 by approximately 9.048 mm |
| Windway inlet height | 3.0 mm |
| Windway length | 57 mm |
| Port angle | 20 degrees |
| Windway and stub pitch | +4 degrees |
| Additional external neck tilt | 6 degrees |
| Labium | 20 degree ramp, 0.4 mm edge, -0.2 mm offset |
| Bowl footprint | 24 mm along the jet by 29.06 mm across it |
| Bowl centre | xw 10 mm, giving longitudinal limits -2 to 22 mm |
| Bowl depth setting | 2.2 mm; this is not the final measured depth |
| Nominal uneven wall | 3 mm finger deck, 6 mm thumb face |
| Pocket back margin | 0.05 mm, following the window outline |
| Left thumb offset | `[-4.0, 0.0]` in the layout's deck coordinates |
| Voicing hash | `bcdd90905c01` (`05e260a6c884` since 2026-12-09, when the hash gained two bowl inputs; same built voicing) |

Reference report: `addon_checks/P4-bowl-80-zb4.md`. Its measured bowl depth is 1.32 mm, with 4.28 mm under the bowl, 2.06 mm over the windway roof, and the original window walls retained to 2.52 mm. These are report measurements for this body; do not apply them as universal constants.

The integrated geometry is already a useful basis:

- `bowl_math.py` handles the height field, floor constraints, smoothing, rim functions, and section areas without Blender.
- `bowl_cut.py` extends the existing ellipse cutter, protects the lower window region, and joins it to the bowl with a quintic transition.
- Bowl fields are in the voicing record and its hash.
- The body solver accounts for the actual hole-wall thicknesses and solves the capped air volume after geometry changes.
- Blender tests inspect exported STL geometry read back from disk.

The aperture is nearly round at this volume, but its kernel shape is still `teardrop`. The word `ellipse` in the older cut names the outer flare construction. Neither label means that a first-class elliptical aperture is implemented.

## 5 Code map

| File or module | Relevant responsibility |
| --- | --- |
| `ocarina_addon/presets/variants.toml` | Selected `P4-bowl` settings |
| `ocarina_addon/presets.py` | Loads variants; `params_for` currently transfers windway length into rule parameters |
| `kernel/voicing.py` | Voicing record, hashes, shape geometry, effective throat calculations |
| `kernel/sizing.py` | Hole sizing, target volume, fitted factors, optional effective throat |
| `kernel/calibration.py` | Calibration file schema and calibrated body sizing |
| `kernel/fitter.py` | Fits window efficiency, hole factors, and pooled breath curve |
| `kernel/measurements.py` | Measurement models, loading, templates, and serialization |
| `ocarina_addon/voicing_geo.py` | Protected voicing geometry, local frame, pocket, neck, preset overrides |
| `ocarina_addon/bowl_math.py` | Bowl calculations independent of Blender |
| `ocarina_addon/bowl_cut.py` | Bowl cutter and throat reporting |
| `ocarina_addon/body.py` | Build sequence, shell-wall iteration, voicing overrides |
| `ocarina_addon/shell_edit.py` | Base and finish operations, uneven outer shell |
| `ocarina_addon/stages.py` | Stage jobs, including the calibrated Stage 3 callback |
| `ocarina_addon/stub.py` | Existing Stage 1 stub recipes; no selected bowl recipe yet |
| `ocarina_addon/checks_geo.py` | Checks on finished geometry |
| `ocarina_addon/report.py` | User-facing build and provenance reports |
| `tests/test_round_bowl.py` | Pure Python bowl tests |
| `tests/blender/test_round_bowl.py` | Exported bowl geometry and options-off regression |
| `docs/04-testing-phase.md` | Existing physical testing plan and acceptance gates |

The main acoustic parameters for generated test bodies are in `[voicing_rules]` and `[hole_rules]`. The older `[voicing]` table supports the earlier study and is not the active test-body specification. Avoid editing the wrong table.

## 6 Confirmed calibration integration problem

### Lookup uses an unresolved voicing

`kernel/calibration.py:size_body_from_calibration` reconstructs `vo0` with `make_voicing(...)` and then calls `cal.eta_w_for(vo0.version_hash)`. The reconstruction does not receive the resolved preset-specific bowl and pitch overrides.

In contrast, `ocarina_addon/body.py` applies `record_overrides(...)` after the supplied sizing function has returned. That updates the geometry record and hash, but cannot retroactively correct the calibration lookup or sizing that already happened.

The following reproduction ran successfully in the integrated bowl worktree. It intentionally injects a synthetic efficiency of 0.77 for the correct bowl hash; it does not represent a measured instrument.

```python
from ocarina_addon import kernel_bridge, presets

k = kernel_bridge.kernel()
preset = presets.get_preset("P4-bowl")
params = presets.params_for(preset, kernel_bridge.load_params())
base = k.voicing.make_voicing(80.0, preset["rating"], params=params)
bowl = k.voicing.with_build(
    base,
    window_cut=preset["window_cut"],
    windway_pitch_deg=preset["windway_pitch_deg"],
    stub_pitch_deg=preset["stub_pitch_deg"],
)
cal = k.calibration.load_calibration(
    "calibration/synthetic-fitted-constants.toml"
)
cal.voicings = {bowl.version_hash: {"eta_w": 0.77}}
result, info = k.calibration.size_body_from_calibration(
    cal, 80.0, preset["rating"], params=params, shape="P4-bowl"
)
print({
    "bowl_hash_with_mock_measurement": bowl.version_hash,
    "calibration_lookup_hash": base.version_hash,
    "returned_source": info["eta_w_source"],
    "returned_cut": result.voicing.window_cut,
    "expected_eta": 0.77,
    "returned_eta": info["eta_w"],
})
```

Observed output:

```text
bowl_hash_with_mock_measurement: bcdd90905c01
calibration_lookup_hash: 16fbfd3131b7
returned_source: fallback
returned_cut: ellipse
expected_eta: 0.77
returned_eta: 0.8601279154703629
```

This is a confirmed integration gap when using the existing calibration API for the bowl variant. It is not evidence that the ordinary Stage 3 preset jobs currently select the wrong calibration for their existing default builds.

### Uneven shells cannot accept calibrated sizing callbacks

In `body.py`, the uneven-wall preset creates `outer` through the shell-edit path. The build then rejects `outer is not None and sizing_fn is not None`. Stage 3 uses a custom `sizing_fn`, so simply adding `P4-bowl` to the stage jobs is insufficient.

Removing that guard alone would also be insufficient: the callback needs the current per-hole wall thicknesses on every iteration, and must maintain calibrated factors, printed geometry identity, and volume conventions.

## 7 Implementation phase A Resolve the design before sizing

Create one resolution step that produces the complete voicing record from the body preset, parameters, explicitly supplied rating, and voicing reference volume. Reuse it for normal builds, edited shells, calibration, stubs, and reports.

Recommended dependency order:

```text
preset and explicit arguments
    -> resolved voicing and model convention
    -> compatible calibration lookup
    -> sizing with current hole walls
    -> geometry and measured hole walls
    -> repeat sizing until convergence
    -> exported geometry checks and provenance report
```

Implementation details:

1. Put record resolution in a module that can be imported without `bpy`. `voicing_geo.py` imports `meshutil`, which imports Blender; a calibration test should not need Blender merely to resolve overrides.
2. Apply the variant's rule overrides, its rating, and its build overrides once. Keep explicit function arguments higher priority than preset defaults.
3. Permit `size_body_from_calibration` to accept an already resolved `Voicing`, or introduce an equivalent explicit design argument. Retain the legacy call path for existing callers.
4. With an explicit record, lookup calibration using that record's identity and carry the same record through `sizing.size_body`.
5. For a known measured voicing, keep the printed window dimensions fixed. A fitted efficiency may affect the predicted lowest note or a deliberately retargeted cavity; it must not silently replace the measured aperture.
6. For an unknown explicit design, report a prior/fallback result. Preserve its geometry by default. Keep legacy prediction behavior, which re-solves a new window, as an explicit separate policy where required by the existing P0-88 workflow.
7. Ensure metadata, measurement template, geometry record, and calibration lookup all identify the same voicing.

An illustrative interface is `size_body_from_calibration(..., resolved_voicing=..., model_context=..., wall_at_holes_mm=...)`. This interface does not exist yet. Avoid introducing two competing ways to specify the same override without a clear precedence rule.

Acceptance tests:

- The reproduction above selects 0.77 and reports an exact match for `bcdd90905c01`.
- A different bowl geometry does not select that entry.
- Known calibrated geometry remains unchanged when efficiency changes.
- The unknown explicit bowl remains identifiable as that bowl and reports fallback provenance.
- Existing default Stage 3 synthetic tests and the held-out P0-88 behavior retain their established semantics.
- Omitted rating uses the variant rating. An explicit rating wins and produces a clearly different design when applicable.

Check every entry point for the last case. The reviewed `headless.py body` parser supplies `medium` by default, which can mask a preset's `soft` rating. During baseline reproduction, pass `--rating soft` explicitly for `P4-bowl`; any change to default precedence needs a regression test.

## 8 Implementation phase B Support calibrated wall iteration

Give the sizing callback or sizing service a documented signature containing both internal cavity length and the current per-hole wall thicknesses. A small explicit context object is also acceptable. Replace implicit positional forwarding with named inputs where practical.

For every shell iteration:

1. Size using the resolved voicing, the selected calibration, and the latest measured walls.
2. Apply fitted hole offset, volume factor, hole end-correction parameter, and compatible position factors exactly once.
3. Preserve the established printed layout when correcting a known instrument. Do not unexpectedly relocate holes because their new diameters change an automatic layout limit.
4. Reconcile inward tubes and their displaced plastic/contained air with the volume convention. If a tube changes, its previous empirical correction may no longer transfer.
5. Rebuild or evaluate the cavity and shell relationship as the existing iteration requires.
6. Measure the new hole walls and stop only at the existing convergence criterion; report non-convergence.

The existing `kernel/sizing.py:size_body` already accepts an explicit voicing and `wall_at_holes_mm`. Use those capabilities instead of duplicating acoustic equations in the Blender code.

Also inspect `shell_edit.finish`: its stored base state and hash check must remain meaningful. Calibration that preserves the selected voicing should not invalidate a base merely because fitted constants were loaded. A genuine voicing change should still require a compatible base.

Acceptance tests:

- A calibrated `P4-bowl` with unequal deck and thumb walls builds through the wall iteration.
- Varying a mock calibrated hole parameter changes diameters in the expected direction and is reflected in the exported measurement template.
- Measured final chimneys agree with the thicknesses used for sizing within the existing tolerance.
- Capped volume is checked against the correct fitted/design convention, without applying volume scaling twice.
- No artificial nominal 4 mm wall is substituted for a measured 6 mm thumb chimney.
- The old options-off P4 body remains unchanged within established numerical tolerances.

Keep the standard Stage 1 to Stage 3 lists unchanged initially. Expose the calibrated bowl through an explicit variant build or a separate experimental job so regression comparisons remain interpretable.

## 9 Implementation phase C Record calibration compatibility

The existing voicing hash covers bowl settings but does not identify every relevant boundary. `UNHASHED_KEYS` includes pocket-back margin and external neck settings used by the selected variant. The comment that no preset uses these keys is stale.

Furthermore, `bowl_field` depends on the actual shell and cavity height fields. An identical parameter recipe applied to a different shell can make a different recess. A parameter hash alone therefore cannot guarantee identical local geometry.

Use separate identities rather than putting the complete instrument into one undifferentiated hash:

| Identity | Suggested contents | Purpose |
| --- | --- | --- |
| Voicing design | Existing dimensions, outline family, lip, jet, bowl recipe, versioned geometry behavior | Identify intended voicing |
| Local acoustic context | Pocket construction, nearby interior and exterior boundaries, relevant neck/baffle geometry, bounded local measurements | Decide whether a voicing calibration can transfer |
| Hole layout context | Positions, axes, cavity shape, chimney/tube construction, rim treatment, fingering mapping | Scope empirical hole position factors |
| Acoustic model | Physical-wall versus effective-throat convention, end corrections, temperature rule, fitter version | Keep fitted parameters mathematically compatible |
| Manufacturing provenance | Printer/material/process identifiers and actual measured dimensions | Track calibration applicability and repeatability |

Start conservatively. At minimum, store the currently unhashed acoustic options, an explicit layout signature, and the model convention. If adding a geometry-derived local signature, use reproducible measurements or canonical geometry with documented tolerances. Raw STL bytes are sensitive to triangulation and tool versions and should not be the sole compatibility test.

Do not include fitted outputs such as the newly solved hole diameters in a lookup key in a way that creates a circular dependency. Store the measured prototype geometry and define an explicit transfer policy for corrected geometry.

Return useful match statuses: exact, legacy compatibility, experimental transfer, and prior/fallback. A legacy hash-only file can remain readable without being presented as proof of a full context match. Preserve existing rule-3 hashes and introduce versioned companion metadata unless a deliberate migration requires otherwise.

Acceptance tests:

- Changing pocket-back margin cannot silently reuse a fully matching calibration label.
- Moving only the left thumb invalidates the applicable layout corrections; its voicing aperture identity may remain unchanged.
- A purely decorative remote edit need not invalidate a local voicing calibration if it leaves the acoustic context unchanged.
- A shell edit that changes the actual bowl surface is distinguishable.
- Switching acoustic throat convention invalidates or explicitly migrates fitted efficiency.
- Old files load with clear provenance; writing new files preserves all necessary identifiers.

## 10 Implementation phase D Strengthen local geometry checks

Preserve the protected lower window walls, lip, jet direction, and selected bowl transition. The geometry refactor should not smooth through the labium to improve appearance.

The reviewed Blender tests verify roof and bowl material largely through rays along the local window normal and compare some corner regions against a bare reference. That is valuable regression coverage, but it does not prove a global minimum thickness in every direction.

Earlier notes reported a 0.18 mm plate under the extended windway corners. The current variant already sets `pocket_back_margin_mm = 0.05` to remove the pocket ceiling responsible for that plate, and its tests check the revised footprint. Do not report the old defect as still present without measuring the current mesh. Similarly, later notes corrected an earlier 0.35 mm measurement interpretation.

Add targeted measurements for:

- Windway floor and roof across the full exit width, including corner strips and the region extending into the window.
- Material between the windway, bowl cutter, and pocket, using opposing surfaces or local normals where vertical rays are misleading.
- Unintended lips, ledges, disconnected slivers, or extra openings left by Boolean operations.
- Pocket continuity and its junction with the cavity, using the current outline-following back edge.
- Thumb-hole clearance to the actual finished recess and enough uninterrupted surface for a seal.

Treat the intentional 0.4 mm labium edge separately from a thin accidental floor plate. A global 1.32 mm threshold would incorrectly reject the designed edge. Keep semantic regions and region-specific limits, with the manufacturing assumptions documented.

Test sensitivity to sampling. The bowl grid is 0.3 mm by default; compare a refined grid and suitable local probes so a narrow defect cannot disappear between sample points. Choose numerical tolerances from convergence and manufacturing needs, not to match one attractive render.

The height-field method assumes the relevant surfaces are representable in the selected frame. Detect unsupported overhangs or ambiguous ray intersections on heavily sculpted shells and produce a clear diagnostic. A volumetric or signed-distance representation is a possible later alternative if supported customization truly requires it; it is not necessary just to improve the selected bowl.

Acceptance tests should include an intentional thin floor defect that fails, the selected corrected pocket that passes, and the unchanged intentional labium edge that remains valid. Keep checks on exported STL readback.

## 11 Implementation phase E Keep shape controls independent

Model three distinct decisions:

1. **Sound-hole geometry:** outline family, area, longitudinal length, width, labium edge geometry, and windway relationship.
2. **Outer recess:** bowl footprint, depth, transition, rim, and material constraints.
3. **Placement:** local frame on the body, windway pitch, and mouthpiece orientation.

This separation allows a bowl-only comparison without accidentally changing jet travel, or a placement comparison without silently changing the sound-hole family. Keep the current cutter approach where it already respects these boundaries.

A true elliptical aperture is optional follow-on work. If implemented, add it as a new family, with explicit major/minor orientation and appropriate geometry/check branches. Do not rename the current near-round teardrop to ellipse and assume it is the same geometry.

For a true ellipse whose full along-jet length is L and across-jet width is W, area is `pi * L * W / 4`. If area and L are fixed, W follows. It is impossible to independently hold area, L, and W fixed while changing arbitrary proportions. State which values a comparison holds constant.

Useful controlled comparisons are:

- Same existing aperture and windway, bowl absent versus selected bowl.
- Same target aperture area and centreline exit-to-edge distance, different outline families, with any required width change reported.
- Same resolved voicing, different placement, tracking the changed surrounding cavity and hole relationship.

An elliptical edge also changes the distance from the jet exit to the edge across the slot. Report that relationship or inspect sections, not only the central distance. Keep current jet-width and exit-height rules initially; do not introduce independent controls without feasibility checks.

Add area/outline consistency, outward opening, no-overhang, hash differentiation, and dimension-readback tests. Keep the old teardrop and rounded-rectangle tests unchanged. Do not claim that an equal-area oval has identical resonance, timbre, or range.

## 12 Acoustic model conventions and research

The lumped model remains a practical first estimate. In simplified form, frequency follows the square root of total effective opening conductance divided by cavity volume. The driven sound also depends on the jet, pressure, losses, and the local geometry.

For a varying passage, the one-dimensional inertance approximation is:

```text
M = rho * integral(ds / A(s))
t_eff = A_window * integral(ds / A(s))
```

The implementation uses sections along z. That is a useful geometric approximation, not a solved three-dimensional flow field. The selected report gives effective throat lengths of 2.403 mm to the nominal outer face and 2.438 mm to the bowl rim. The original ellipse cut, under the same convention, gives 2.440 mm. Both differ from a literal straight 4 mm tube.

Keep the owner-selected 4 mm convention for the initial calibration integration. Do not replace it with effective thickness and carry the previous efficiency forward unchanged. Efficiency and end corrections partly compensate for the chosen model convention. A later model comparison must refit each convention on the same observations and assess a held-out instrument or condition.

The report's alternative predicted volumes near 93 cm3 are model outputs under changed throat assumptions, not measurements or a reason to enlarge the selected 80 cm3 body now.

Relevant external sources, read during the review:

- [Kobayashi et al., 3D Calculation with Compressible LES for Sound Vibration of Ocarina](https://arxiv.org/abs/0911.3567), 2009. Models the coupled jet and Helmholtz resonator and varies blowing velocity. Supports separating passive resonance estimates from driven sound behavior. It does not establish the correct dimensions for this printed bowl.
- [Laurens et al., Effective conditions for the reflection of an acoustic wave by low-porosity perforated plates](https://arxiv.org/abs/1401.1095), 2014. Treats conductivity for circular and elliptical perforations under inviscid, no-mean-flow assumptions. Supports attention to opening geometry and end effects; it is not a validation of ocarina voicing under blowing.
- [Robert Hickman, Ocarina playing characteristics and timbre](https://pureocarinas.com/ocarina-playing-characteristics-timbre). Maker observations connect shape and proportions with timbre, pressure behavior, and range. Use these as design hypotheses, not guaranteed performance for an equal-area substitution.
- [Robert Hickman, Recognising badly tuned ocarinas](https://pureocarinas.com/measure-ocarina-breath-curve). Describes checking adjacent fingerings at unchanged breath pressure to identify irregular tuning transitions. Supports evaluating the shape of the breath curve as well as isolated note accuracy.
- [Robert Hickman, A study into the effect of ambient temperature on ocarina breath curves](https://pureocarinas.com/study-ocarina-breath-curves-temperature). Measures different pitch offsets across fingerings and reports note-dependent pressure response. Its single-instrument, uncalibrated-pressure measurements support the experimental method, not transferable pressure values or universal coefficients.
- [Robert Hickman, How ocarinas work](https://pureocarinas.com/how-ocarinas-work). Discusses the voicing neck and sound-production limits. An external decorative neck is not automatically the constrained internal volume described there.

Local research to retain: `docs/01-source-review.md`, `docs/03-parametric-findings.md`, `docs/04-testing-phase.md`, `docs/09-kernel-and-decisions-challenged.md`, and `references/heuer-video2-alto-c-tolerances.md`. Preserve the distinctions between measured reference dimensions, maker advice, model derivations, and provisional design thresholds.

## 13 Implementation phase F Extend measurement and breath modeling

The existing `_fit_breath` in `kernel/fitter.py` pools pressures from all supplied bodies into one log-linear relation with note index. It does not model pitch as a function of pressure for each fingering. Existing measurement records contain frequency takes and pressures, but an extended format should pair observations explicitly rather than rely on the lengths or order of separate arrays.

Add a backward-compatible measurement representation or a versioned extension containing:

| Field | Purpose |
| --- | --- |
| Instrument and specimen ID | Separate different physical copies and repeated takes |
| Design, context, layout, and model identifiers | Establish calibration compatibility |
| Fingering state | Explicit open holes, including cross-fingerings when measured |
| Pressure in Pa and frequency in Hz | Paired observations |
| Take ID and time/order | Trace repeats, warm-up drift, and upward/downward pressure sweeps |
| Room temperature and available internal temperature | Match the fitted temperature convention |
| Warm-up and measurement method | Distinguish instrument state and acquisition procedure |
| Speaking status | Clean, airy, unstable, or absent, with defined assessment method |
| Onset and break pressure | Bound the usable response; absent observations remain unknown |
| Optional audio or spectral reference | Support timbre/noise and high-note assessment |
| Synthetic flag and provenance | Prevent invented data from becoming measured validation |

Do not fabricate internal temperature when only room temperature was observed. Store the existing temperature estimate as an estimate under its named rule.

Start with per-instrument and per-fingering response summaries. If sufficient data exist, fit a local pressure response in cents around an in-tune operating point, or a monotone interpolant across observed samples. Avoid extrapolating outside the stable measured interval. A per-note coefficient is an empirical local fit, not a universal law.

Separate the deliberate A4/B4 subhole behavior from the main C5-F6 curve when assessing smoothness. Do not force one global exponential to erase a real low-note pressure transition or average distinct voicings together.

Acceptance tests:

- Old measurement files still load and retain their meaning.
- New paired records round-trip without loss or reordering.
- Missing pressure and no-speech observations are handled without invented frequency values.
- Synthetic examples with different per-note pressure sensitivity remain distinguishable.
- Different instruments or voicing families are not silently pooled into one response curve.
- Reports show the pressure and temperature conditions of a tuning verdict.

Do not immediately add an unvalidated pressure correction to production hole sizing. First implement collection, reporting, synthetic recovery, and held-out evaluation. The present geometry factors can absorb pressure effects; adding a second correction without refitting risks double-counting.

## 14 Preserve and extend the tuning tests

Keep existing project gates from `docs/04-testing-phase.md`:

- Gate 1: a stub speaks cleanly and can rise by at least a semitone without screeching, under the plan's test procedure.
- Gate 2: the P0 ladder is explained within 30 cents RMS under the stated parameter-sharing assumptions; repeated P0-80 copies agree within approximately plus or minus 8 cents.
- Shape investigation: consistent differences above roughly 15 cents trigger further investigation.
- Gate 3: corrected bodies lie within plus or minus 15 cents, and held-out P0-88 within approximately plus or minus 20 cents.

These are project acceptance targets. They are not universal physical constants or published guarantees of ocarina quality. The conductance-ratio ceiling and closed-cavity mode margin are also screening rules. Passing them cannot establish high-note speech or predict timbre.

Add the following evidence layers:

| Layer | What it establishes | What it does not establish |
| --- | --- | --- |
| Kernel tests | Equation and sizing consistency, expected limits and directions | Accuracy on a physical instrument |
| Synthetic fitting tests | Parameter recovery under the assumed model | Validity of the assumed model |
| STL geometry checks | Built dimensions, topology, volume, clearances | Driven acoustic response |
| Closed-cavity modes | Potential nonuniform internal modes and shape concerns | Open-hole resonance or jet stability |
| Open-hole passive acoustics | Resonances and losses under stated boundary conditions | Full blown sound production |
| Physical pressure and pitch measurements | Actual behavior of a specimen at recorded conditions | Automatic transfer to different geometry or process |

For software acceptance, include perturbation tests whose outcomes are physically meaningful: a larger cavity lowers the lumped resonance with other factors fixed; increasing opening conductance raises it; changing a model convention requires compatible calibration; a wrong layout cannot pass as an exact calibration match.

When physical testing is resumed by the owner, prepare a controlled comparison rather than changing aperture, bowl, windway, cavity, and thumb layout simultaneously. Start with the same window and windway with and without the bowl, preserving the near-field boundaries as far as practicable. Then test the complete instrument through A4-F6, particularly D6-F6 and the subholes.

A small stub is useful for voicing screening, but it has a different volume and operating frequency. Its efficiency and break pressure are not automatically the full body's. The bowl also depends on its surrounding shell. A new bowl stub must reproduce the relevant local environment or clearly state what differs; verify any transfer on the full body. No current Stage 1 recipe carries the complete selected bowl design.

Measure repeated takes and specimens, pressure sweeps in both directions where useful, and the pressure needed for in-tune notes. Define acceptable noise and stability criteria before judging designs, rather than selecting thresholds afterward. Reserve at least one specimen, volume, or condition for prediction validation.

For an intermediate numerical improvement, investigate passive acoustics with the actual open-hole states and appropriate radiation boundaries. Compare representative low, middle, and high fingerings. Do not treat the existing closed-wall eigenproblem as that analysis. Full compressible flow simulation is a later option if a focused question justifies its cost, not a prerequisite for the calibration fixes above.

## 15 Remaining playability issue

The selected report has an expected pad-limit failure: the printed right-thumb diameter is approximately 13.76 mm against a 12 mm limit. The nominal solution has additional thumb limits exceeded. These are allowed experimental failures in the current stage convention, not evidence that every player can seal the instrument.

Retain the failure visibly. Possible later studies include reducing the local thumb chimney with a controlled inner relief, revisiting cavity/voicing requirements, or another hole treatment. Each can change acoustics or calibration scope. The earlier undercut proposal is parked; do not activate it as part of an unrelated calibration refactor.

The selected left-thumb move is an ergonomic and layout change. Preserve it while implementing calibration. Separate its effect from any future bore, chimney, or rim experiment.

## 16 Tests actually run during the review

| Checkout and suite | Result |
| --- | --- |
| Top-level `shell-edit-prototype`, kernel | 133 tests, OK |
| Top-level `shell-edit-prototype`, plain Python | 102 tests, OK |
| Integrated bowl worktree, kernel | 136 tests, OK |
| Integrated bowl worktree, plain Python | 117 tests, OK, 2 skipped |
| Integrated bowl worktree, Blender `TestRoundBowl` and `TestOptionsOff` | 8 tests, OK, no skips |

The review did not rerun the full Blender suite, extension-install suite, or all three generated stages. The targeted bowl tests disable the cavity-mode computation and exclude that disabled check from their failure list; their pass does not revalidate the cavity-mode report.

Blender 5.1.2 initially crashed during Metal backend initialization inside the execution sandbox, before running Python tests. The same targeted command ran successfully outside that sandbox through the tool's approved escalation mechanism. Do not alter geometry or weaken tests to address that startup failure. In another session, follow the available execution permissions rather than assuming escalation is necessary or already granted.

## 17 Commands for the next session

Run from the integrated implementation worktree. These paths describe the reviewed Mac; use the appropriate installed programs elsewhere.

```bash
cd /Volumes/Projects_SS/Parametric_alto_C_Ocarina/.claude/worktrees/shell-edit-low-voicing-h7-a20bca
export BLENDER=/Users/aleckmdl/Applications/Blender-5.1.2.app/Contents/MacOS/Blender
export OCARINA_PYTHON=/Users/aleckmdl/.venvs/ocarina/bin/python
export PYTHONDONTWRITEBYTECODE=1
export PYTHONIOENCODING=utf-8
"$OCARINA_PYTHON" tools/run_tests.py kernel plain
```

Targeted bowl regression:

```bash
"$BLENDER" -b --factory-startup --python tests/run_blender_tests.py -- TestRoundBowl TestOptionsOff
```

Broader verification after geometry, build-path, packaging, or schema integration changes:

```bash
"$OCARINA_PYTHON" tools/run_tests.py
```

Use separate scratch destinations for baseline and candidate stage output. A scratch variable is intentionally specific to this task:

```bash
oca_review_dir=$(mktemp -d /private/tmp/ocarina-review.XXXXXX)
"$BLENDER" -b --factory-startup --python ocarina_addon/headless.py -- stage1 --out "$oca_review_dir/stage1" --reports "$oca_review_dir/reports1" --no-renders
"$BLENDER" -b --factory-startup --python ocarina_addon/headless.py -- stage2 --out "$oca_review_dir/stage2" --reports "$oca_review_dir/reports2" --no-renders
"$BLENDER" -b --factory-startup --python ocarina_addon/headless.py -- stage3 --calibration calibration/synthetic-fitted-constants.toml --out "$oca_review_dir/stage3" --reports "$oca_review_dir/reports3" --no-renders
```

Inspect CLI help in the current checkout before relying on old option behavior. Keep generated baseline reports intact. Compare voicing identity, capped volume, aperture and lip dimensions, hole sizes, and check classifications. For intentional calibrated results, compare against the intended change rather than requiring identical geometry. Reserve byte-for-byte STL comparisons for unchanged inputs in the same controlled toolchain.

The existing tests use temporary directories and may clean them on completion. Capture their logs if they are needed for the implementation record. Never kill Blender processes by name; the owner may have an interactive Blender session open.

On this exFAT workspace, macOS `._` sidecar files can generate Git pack-index warnings. They are not source files. Do not delete files inside `.git` or include sidecars in artifact scans. Do not rewrite the repository's line endings to make a diff look cleaner.

## 18 Suggested sequence and completion criteria

Work in this order:

1. Record the actual baseline, including existing uncommitted changes.
2. Add the calibration mismatch reproduction as a meaningful regression test.
3. Resolve the complete voicing before calibration lookup and propagate it unchanged.
4. Support calibrated per-hole wall iteration and test a corrected bowl build.
5. Add calibration-context and model provenance with backward-compatible loading.
6. Strengthen local windway/pocket geometry checks without altering the selected bowl unnecessarily.
7. Add paired pressure-pitch records and per-instrument reporting.
8. Consider a true ellipse family or a new acoustic model only as a separately identified experiment.

Prefer one coherent change per local commit if committing is requested or appropriate to the ongoing implementation workflow. Keep unrelated dirty files out of commits. Do not push or merge under the existing local-only decision.

The core integration is complete when:

- The correct bowl calibration is selected and has a demonstrated effect on sizing.
- The uneven-wall bowl and edited-shell path use the same calibration semantics.
- Geometry identity cannot be changed after lookup without triggering a compatibility check.
- A moved hole or changed acoustic convention cannot silently reuse incompatible fitted factors.
- Existing default stages retain their behavior, except for explicitly justified fixes recorded with evidence.
- The selected pocket, lip, aperture, and bowl pass exported-geometry checks.
- Synthetic data remain visibly synthetic in files, reports, and APIs.
- New measurements can represent paired pressure/frequency observations without breaking old files.
- Remaining expected pad failures and unmeasured acoustic behavior are reported accurately.

The implementation session should finish with changed files, design decisions, tests actually run, any failed or skipped checks, before/after evidence for the bowl calibration path, and the next unresolved physical question. A passing test suite must not be described as proof that the ocarina is musically tuned.

## 19 Starter instruction for a new session

> Read `prompts/low-voicing-oval-calibration-handover.md` from the top-level project checkout, then locate the current integrated bowl implementation. Start with the confirmed calibration lookup mismatch and calibrated uneven-wall sizing. Preserve rule version 3 defaults, the selected optional `P4-bowl` geometry, its 4 mm acoustic convention, and the chosen left-thumb move. Account for existing dirty work before editing. Implement and verify the core integration before adding a true elliptical sound hole or changing the acoustic model. Preserve the existing tuning gates and synthetic-data labels. Keep all work local and do not initiate printing.
