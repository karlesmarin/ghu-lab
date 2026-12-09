# HANDOFF — GHU Lab

## 2026-12-09 — Torus twist visual section (local)

`src/sections/torus_twist_section.js` is live in the rail under **Torus geometry ·
research**. It reads `SL₂(ℤ)` matrices as finite-order torus orbifolds or hyperbolic
cat maps, renders fixed points/branes in 2D and 3D, and places the matrix in the Klein
disc. The scope and reproduction note is [`docs/torus-twist.md`](docs/torus-twist.md);
the bilingual guide and inline section help are generated from the two user-guide JSON
catalogues. Arnold and `p = 229` are included as presets. Cat maps carry no physical
interpretation here.

Local verification for this addition: focused contract 8/8; full build 10,885 checks
across 87 harnesses; `drive.mjs` 212/212; targeted capture clean. The global browser
tier was not completed in this session. Commit `e79cbe9` is local only; do not push or
publish without Carles's review. Existing unrelated worktree changes are preserved.

## 2026-10-17 — certified matched profiles (release)

Boundary research gains one instrument with two independently certified queries.
No new menu/card: 30 sections, 11 cards and 3 Simulator modes remain.
See [scope, evidence and replay](docs/matched-profiles.md). The certificate ZIP is
embedded, including its functional proof, exact witnesses and independent verifier.
The mathematical tools are maintained in Excovery. New parameter choices must pass
independent certification before admission; this instrument has no unverified import.
This is not a Lean formalization or certification of the complete GHU model.
Older dated notes and teaching media below keep their historical scope.


Final local validation: 10576 source checks / 82 harnesses for the integration,
followed by the final cosmetic corrections and all 21 current browser gates.
The two language gates report no missing visible or computed phrases across
47 Demos. Site: 34 checks; guides/manuals: 135; 5180 local links, none broken;
general player: 35; mathematical/supplement player: 221; guide browser: 206.
The main films have 47 chapters / 178 scenes per language (3455 media checks).
The mathematical films have 46 chapters. The current revisions are
2026-10-17-certified-profiles and 2026-10-17-mathematics-profiles.
A post-capture global shortcut translation and build timestamp are the only
live-app text differences; the exact captured app remains available for replay.
Preview locally with the existing tools/mathematics_video/preview.mjs server.
Publication authorized by Carles on 17 October: commit and push the reviewed source
to ghu-lab and the generated site to ghu-explorer, then verify GitHub Pages.
Excovery and private research remain outside the public repositories.

## 2026-10-14 — hypotheses, certificates and complete teaching media

The eleventh card lives inside Same potential?; do not add a duplicate menu section.
Engine/reference: `src/modules/hypothesis_compare.mjs`, `hypothesis_reference.mjs`;
card/figures: `src/sections/hypothesis_card.js`, `src/view/hypothesis_plots.js`.
The shared 10-scene Demo is generated from `tools/video_guide/storyboard.json`.
The older `hypothesis_demo.js` is retained as history, not loaded in the app.

Current tutorials: 47 chapters / 175 scenes in each language; mathematics: 43 chapters.
Spanish hypothesis chapter: 45:16–49:10. Read `docs/video-guide-production.md` for
cover generation, playback checks and production commands. Avoid seeking to zero
on initial metadata load: it hides the native poster behind the first black frame.

Data and provenance: `data/hypothesis_comparison/index.html`; formal/numerical scope:
`proof/hypothesis/notes.html`, `certificates.json`, `certify.py`. The notes are hash-pinned
scientific evidence; changing them requires rebuilding dependent certificates/references.
The complete catalogue has 59 Lean declarations in five files, including ten rational
hypothesis identities. The extracted bundle replays 296 hypothesis checks.

Still open: compatible GHU prediction for the measured CMS spectrum, observed fit,
full-integral/Bessel error bounds, global minimum, omitted physical sectors and the
approximately 7.4% quartic fit/table discrepancy. Visual agreement is not validation.

Read README.md and SITE.md for current counts and publishing. Preserve older dated
media and frozen papers. The source and generated-site repositories must both be
updated to make a release visible online.


## 2026-10-12 — boundary research, app 0.2.1 / tool 1.0.0

Anomalies → Boundary research is the tenth embedded experiment. Pure engine:
`src/modules/boundary_research.mjs`; SVG views and input interactions:
`src/view/boundary_plots.js`; dedicated numerical and Chromium harnesses:
`_test_boundary_research.mjs` (159 checks) and `build/boundary_research.mjs` (25 checks).
The existing research-card lifecycle calls an optional `rendered` hook after each render;
listeners remain attached to disposable nodes, with no background animation or global listener.

Read `docs/boundary-research.md` for equations, API, examples, exact arithmetic bounds and
scientific scope. The linked 2D/3D plots share a 25 × 25 sampled mass grid; selection in 2D
recomputes continuous coordinates, whereas 3D selection uses the nearest node. Camera angle
does not change physics. Profile M is a separate example, not an SO(20) bulk mass.
Full local/global anomaly cancellation remains unknown.

`src/view/boundary_language.js` translates only this card's visible text and accessibility
labels in place. It preserves event handlers, numeric state and SVG metadata. The local
English/Español buttons share the help-language selector; URL `lang=es` initializes the
same language used by the demo. The Spanish guide names the translated controls. A switch
back to English restores original text; the browser gate checks both directions, invalid
inputs and a complete direct Spanish demo. Record separate EN/ES interface captures for
the full video (`record.mjs <recording>/<language> --language=<language>`).

Guide generator: `tools/add_guide_boundary_research.py` (EN/ES). General video generator:
`tools/video_guide/add_chapter_boundary_research.py`; revision `2026-10-12-boundary-research`,
45 chapters / 154 scenes. Keep `src/site/video-2026-10-10-demos.html` and its media frozen.
Guides validate against the completed current video chapter manifest: after adding a chapter,
capture a development app, render and verify the revised full video, then run all final gates.
Do not mistake a pre-video guide-coverage failure or `--skip-tests` build for publishable evidence.

## 2026-10-10 (late) — KK-gluon card after an external review

`changes/2026-10-10-kk-gluon-review.md`. Published RS point now carries all nine c (`cQ2`, `cU2`, `cD1`, `cD2`; null =
the light value, so the other presets are unchanged). ATLAS control with the benchmark's chirality (g_tR ≈ 4 g_s):
within 15% only 1–4 TeV, 4.5–5 TeV pinned as a known deviation (ratio 0.82–0.85); the mass slope is open (T132).
`ttsReferenceCheck` returns `{…, checked, tolerance, passed, failures}` and fails on empty/NaN blocks (the KK card shows
it); `ttsSolve` refuses non-symmetric matrices; `xsSigmaBW` gives 0 for no top coupling with BRX 0, throws for BRX > 0.
New value `tt_spectrum_dchi2_normalisation` (theory error fully correlated). `tools/alphas_table_check.py` (docker
ghu-pdf) → `data/alphas_table_check.txt`. Harness counts now: `_test_tt_spectrum` 91, `_test_resonance_xsec` 46,
`_test_kk_gluon_lhc` 43. Still open from the review: dijet templates (NWA vs CMS's 15/20% curves), status vocabulary
(two axes), recomputing only what ttTheory changes.

Video revision `2026-10-10-demos` (`tools/video_guide/add_revision_demos.py`): all 44 chapters re-recorded so the
screens show the 🎬 Demo buttons; chapter 43 starts the KK card's demo (`.cdm-btn`) and stops it (`[data-cdm-stop]`);
`make_demo_scripts.mjs` drops both from the generated demos. Previous revision frozen as
`src/site/video-2026-10-10-kkgluon.html`. Narration needs Windows PowerShell 5.1 (`powershell.exe -File narrate.ps1`):
pwsh 7 has no System.Speech.

## 2026-10-10 — the first KK gluon against ATLAS and CMS data (ninth experiment card)

**Collider → First KK gluon at the LHC.** Flat GHU coloron or warped zero-mode quarks; couplings, Γ/M, BR, LO
σ × BR(tt̄) versus the ATLAS 2025 observed limit and σ × B × A(dijet) versus CMS spin-1 limits interpolated to the
width, stated as r; low-tail and pole shares of σ(tt̄); links to RS anomaly flow, warped SU(6) and the top-KK Higgs
reference. Methods, data and controls: `docs/research-extensions.md` (section of 10 October); study:
`research/2026-10-10-kkgluon-fourtop/`.

New modules (all DOM-free, one scope-safe prefix each): `rs_fermions.mjs` (rf…), `resonance_xsec.mjs` (xs…,
including the shared chirality-aware `xsTopThreshold`), `kk_gluon_lhc.mjs` (kkg…), and three generated reference
modules (`xs_lumi_reference`, `xs_limits_reference`, `rf_benchmark_reference`; regenerate with
`node tools/make_xs_references.mjs` after changing anything in `data/`). Harnesses `_test_rs_fermions` (323),
`_test_resonance_xsec` (43), `_test_kk_gluon_lhc` (35); browser checks in `build/extensions.mjs`; guide `kkgluon` in
both catalogues (`tools/add_guide_kkgluon.py`, writes bytes to keep LF).

**Same day, m(tt̄) spectrum with interference.** `tt_spectrum.mjs` (tts…): LO q q̄ / g g → tt̄, the octet and its
interference with QCD, averaged over the 15 bins of CMS TOP-20-001 (`tt_cms_reference.mjs`, pinned by
`tools/pin_hepdata_cms_ttbar.py`; HEPData covariance bins are numbered from 1). Δχ² = Δᵀ(C + diag(δ_th d)²)⁻¹Δ with
Δ = R × data (a sensitivity, not a limit; δ_th = card field `ttTheory`, default 10%). Independent reference
`tools/tt_spectrum_reference.py` (Dirac traces, differential Combridge, LHAPDF directly) → `data/tt_spectrum_reference.json`
→ `tts_reference.mjs`, recomputed live in the card's certificate `tt_spectrum_reference`; harness `_test_tt_spectrum`
(85, with three formula mutants caught outside it). The interference sign below the pole is −sign(v_q v_t): the earlier
"constructive below the pole" text held for the warped reference point only and has been corrected everywhere.

**Same day, 🎬 demos everywhere.** `tools/make_demo_scripts.mjs` turns the video storyboard + user guides into
`src/view/demo_scripts.mjs` (44 demos, 144 steps; TTS spellings undone: "C M S"→CMS, "S U siete"→SU(7),
"zero point seven"→0.7; video-only sentences rewritten, each rewrite asserted). `card_demo.js` runs them with the
recorder's action semantics (set/click/canvasClick/scroll/button/demoStart, value persistence, busy wait); section
buttons come from `howToBlock` (`cdmSectionButton`, a menu when a section has several), card buttons from `rxMount`.
**After editing the storyboard or a guide, run `node tools/make_demo_scripts.mjs`** — `_test_demo_scripts.mjs`
fails otherwise. `build/demos.mjs` (browser gate 15) runs all 44 to their panel, plus two negative controls.
The nine cards have hand-written scripts in `src/view/card_demos_cards.js` (presets, live numbers, wording chosen
from the value; panels are thunks because sections load after views). Sections: hand-written for hierarchy, samepot,
collider, predict, atlas7, anomalies, escape, multiplets, screen and the Simulator modes higgs-production, neutrino-ring,
cms-hnl, decays and every remaining section in `card_demos_sections.js` (banners quote live page text via cdmBT/cdmS/cdmFind: block-aware by computed
style, textContent not innerText; abbreviations and <br> do not end sentences; batch-3 sections close with
the guide reading via `explain: 'guide'`); only `start` and `exports` use the storyboard.

**Same day, 🎬 card demo.** `src/view/card_demo.js` (cdm…, after tafagent's demos): a Demo button in a card's
heading runs scripted steps through the card's real presets and inputs, with a top banner (numbers read live from the
model), highlights, a ✕ stop, and a closing "How to read" panel; `#s=<section>&demo=<card>` autostarts, `lang=es`
switches language, `demoSpeed` scales pauses (tests). Wired from `rxMount` (`cdmButton`). Only `kkgluon` has a script
so far; adding a card = one entry in `CDM_DEMOS`. Five browser checks in `build/extensions.mjs`. The guide manual
generator now drops pictographs (pdfLaTeX has no emoji glyphs).

**Same day, video revision `2026-10-10-kkgluon`.** Chapter 43 *First KK gluon at the LHC* (five scenes) inserted by
`tools/video_guide/add_chapter_kkgluon.py`; all 44 chapters recaptured, narrated (Zira/Helena), rendered and verified
outside the tree (`../video-rec-2026-10-10`; imageio-ffmpeg 0.6.0 from `--vendor ../video-vendor`).
`tools/video_guide/publish_revision.py` copies a verified recording into `media/video/<revision>/` with its manifest
and switches `current.json`; it refuses if the storyboard or `app/index.html` changed after verification. The 8 October
certification page is frozen as `src/site/video-2026-10-08-certification.html`; `build/video_guide.mjs` now takes its
chapter counts from the storyboard and checks the new chapter link and the frozen page.

External engines used offline (outputs pinned): SageMath image for the 40-digit reference; `tools/pdf.Dockerfile`
(LHAPDF 6.5.6 from conda-forge) for luminosities and the CTEQ6L1 systematic. HEPData downloads are a documented curl
step (urllib gets 403).

Findings worth knowing before touching it: the ATLAS benchmark's "Γ/M = 30%" and "BR = 92.5%" are inconsistent at first
order; CMS's coloron curve above 6 TeV differs from ours by the PDF luminosity ratio, not by an error; the flat-GHU KK
gluon (Γ/M ≈ 0.16) crosses the CMS width-interpolated dijet limit near 4.6 TeV, while the narrow-limit reading (and the
6.6 TeV quoted in `experiment.mjs`) does not apply to a 16%-wide state — exactly what the Collider dijet card already
said in words; it now links to this card, which computes that reading. Open: α<sub>s</sub>(Q) from the PDF set instead of one-loop
running; QCD interference; differential tt̄ against CMS TOP-20-001; ΔF = 2 flavour; KK-tower coherence; a video chapter.

## 2026-10-07 — neutrino identifiability and descriptive figures

Current inventory: **29 menu sections, three Simulator modes, eight experiment cards and four
archived study categories**. Ten October additions means eight cards plus Majoron and conditional
bounds; these organization levels overlap and must not be added into a panel count.

Simulator → Neutrino ring → Fixed light inputs now sweeps nine reconstructed paths, with five
linked figures: heavy centre, splitting, vacuum current factors, magnified normalized difference
and the archived DeepCore 2018 standard-three-neutrino map. Shared flavour/ring inputs, comparisons,
permalinks, JSON, global result export and all SVG metadata preserve the calculation. Domain failures
are unevaluated; tiny numerical shape noise is labelled before display at zero.

`tools/neutrino_identifiability.mjs` archives 738 points in `research/2026-10-07-neutrinos/`.
`tools/plot_neutrino_identifiability.py` generates scientific SVG/PNG/PDF figures. Data hashes,
grid conventions, normalization equations and reproduction are in `docs/neutrino-identifiability.md`.
The 2018 map is not a latest-data claim, a ring fit or independent data to add to NuFIT.
The 2024/2025 Harvard metadata endpoints returned HTTP 403 during this delivery.

Validation for this release: **5,503 source checks / 65 harnesses, eleven browser gates, 30 site checks**.
The new source harness contributes 1,608 checks; its independent NumPy/SVD cases and 360
current-factor samples are distinct from the browser implementation. The dedicated browser gate
checks real controls, exports, missing values and desktop/mobile presentation. Earlier release
counts below describe their historical snapshots.

Matter propagation, detector/weak-input treatment, a likelihood allowing nonunitarity, coherent
multi-state production/decay and radiative stability remain open. No new exclusion is inferred.


> State at 2026-10-07. The section below is the newest; the earlier handoffs follow it
> unchanged and are still the map of the code.

## 2026-10-07 — 🧭 complete laboratory inventory and current neutrino scope

Both READMEs and the public home/docs now describe the complete laboratory before the
navigation catalog: 29 menu entries, three Simulator modes, seven attached experiment
cards, integrated diagnostics and three archived batch studies. These are overlapping
levels, not an additive panel count. The nine October additions are the seven cards
plus the Majoron and conditional-bound extensions. The catalog now follows registry
order, including Conjugate boundary conditions before BLKT.

`tools/laboratory_inventory.py` derives sections, cards and modes from their source
registrations and emits `docs/laboratory-inventory.json`; the companion Markdown guide
gives routes, experiments, datasets, engines, exports and first checks. Site counts are
also derived from the registrations. Existing historical counts below remain historical.

The neutrino guides, model explanation and exported unknown-width reason now acknowledge
the implemented leading Majoron light/heavy channels and the separate three-copy flavour
reconstruction. The full model width and a joint flavour/experimental fit remain unknown.
No numerical model or result changes in this inventory update. The source and browser
gates must be rerun because the corrected explanation is part of the compiled app.

## 2026-10-07 — integrated histories, conditional certificates and reproducible exploration

**Historical closure validation: 3,895 checks / 64 source harnesses; ten browser gates; 30 site checks.**
The closure browser gate contributes 21 checks, and the archived batch studies have twelve separate
record checks. Earlier counts below are historical. The menu still has 29 sections.

- `src/modules/thermal_history.mjs` and the attached `thermalhistory` experiment in
  `src/sections/research_extensions.js` integrate refined PhaseTracer actions in the Simulator's
  builder view. `tools/thermal_history_run.py` prepares matching action tables. Nucleation,
  percolation, completion and a gated acoustic spectrum retain explicit cosmological assumptions.
- `tools/candidate_bounds.py`, `tools/check_candidate_vacua.py` and
  `tools/build_closure_references.py` prepare the conditional certificates and independent witnesses
  used by Screen a table. Convention changes withdraw unmatched bounds. The small-angle result
  is not promoted to a full-potential theorem.
- `tools/explore_higgs_degeneracy.py`, `tools/explore_thermal_assumptions.mjs`,
  `tools/explore_candidate_rungs.mjs`, `tools/check_exploration_vacua.py` and
  `tools/plot_exploration.py` reproduce the three studies under `research/2026-10-07/`.
  The exact command list and artifact descriptions are
  in [the report](docs/research-exploration-2026-10-07.md) and its linked inventory.
- Both repository READMEs, panel help, public home/docs, result-card guidance and the change log
  describe the same routes and scope. Application tests and the site builder remain the release
  gates. Preserve the July tools and all archived editions when deploying.

The Higgs compensation is a known degeneracy reproduced with actual pinned datasets. The thermal
amplitude envelopes vary supplied assumptions. The candidate scan tests 80 selected potential
classes after an approximate mass prefilter, with k=4 budget-limited. Do not infer a common GHU
likelihood, an exhaustive full-potential ceiling or predicted plasma parameters from these studies.
Interactive profile scans, a resumable candidate queue and wall/reheating dynamics are proposals,
not implemented panels. The earlier frozen October deliveries remain separate evidence.

## 2026-09-16 — publish the compiled panel and update the public information

`ghu-lab` holds sources; GitHub Pages serves `ghu-explorer/main`. Pushing the source commit
does not deploy the ignored `app/` artifact. The public README, home page, documentation and
change log now introduce the gravity–gauge panel and link directly to it. The site templates
contain a quick start, controls, interpretation and limits; the source README explains the
two-repository publication path.

The site loader explicitly excludes `h185_reference.json` from published group records.
It contains spectral reference data, not another gauge group; malformed group files still fail.
The exact committed app passed 2,124 checks in 49 harnesses, 208 driven interaction checks,
464 extreme renders, and the layout, listener and lifecycle gates. Earlier uncommitted cbclass
work stays separate from the published artifact.

## 2026-09-15 — Gravity–gauge · 3D, an interactive diagnostic in the app

**The new panel is in the rail**, under `Gravity & gauge · research`, and has its own model,
permalink, header card/LaTeX exports and how-to entry. Open `app/index.html#s=gravitygauge`.

`src/modules/gravitygauge.mjs` evaluates the positive H185 kinetic family and solves the first
massive gauge-NN root. `data/h185_reference.json` pins the three paired DD/tensor masses for
each of p=1 and p=1.1 with a Python/SciPy provenance hash. `src/sections/gravitygauge_section.js`
uses the existing surface renderer for a live response landscape and an exact-mass 3D plot.
Pointer picking changes eta and the extra-dimensional source position; both plots rotate,
and the table, exports and permalink read the same state. No flat-space tower offsets are
used for the warped masses. Resize observers and surface controls detach when the panel closes.

Help is in `src/view/howto.js`, the panel itself, and `docs/h185-gravity-gauge.md`. The global
footer now says reference inputs are identified per panel, since claiming nothing is precomputed
would contradict the declared reference roots.

Validation: the ordinary build includes `_test_gravitygauge.mjs` (104 checks against independent
Python/SciPy values, off-grid convergence, input rejection, and the compiled engine). The full
mathematical gate passes **2 124 checks across 49 harnesses**. The new panel also passed 20 checks
in Chromium: real pointer rotation and picking, presets, domain rejection, own-model JSON/LaTeX,
permalink reload, leaving/returning, reset and mobile layout, with zero browser exceptions.

Scientific scope: the full paired DD spectrum stays fixed while residues and Wilson kinetic
normalization vary at fixed g4. Gauge NN is an unprotected control. The p>1 bulk scalar realizes
Z(phi); scalar/radion stability, cutoff, a complete GHU potential and collider rates remain open.
This is a diagnostic example, not a claim of experimental discovery or a completed unified model.

The change is local to this lab. Previous source edits and the earlier handoffs are preserved.

## 2026-09-15 — the vacuum verdict now says what it did NOT test, and a caveat that was an overclaim came out

**Build green: 1 982 checks across 47 harnesses · `drive.mjs` 206/206 · site 30 ok ·
`layout.mjs` 0 to fix, 17 boxes that scroll · `extremes.mjs` 448 clean renders ·
`leaks.mjs` nothing grew, 0 console over both walks · `lifecycle.mjs` 9 panels started and
abandoned, nothing left behind · 27 sections live, 1 listed and not built.**
Deployed to `ghu-explorer/app/index.html` (same build, 20:14).

### 1. The angular vacuum declares its scope, and it travels into BOTH exports

`hierarchyModule`'s `vacuum` result now carries

```
scope: { geometry: "fixed",
         varied_fields: ["wilson_line_phase"],
         radius_stability: "not-evaluated",
         joint_higgs_radius_stability: "not-evaluated" }
```

and the `source` string opens with *«Angular vacuum at fixed geometry. Radius stability and joint
Higgs-radius stability: not evaluated.»*

**Why it matters and why it is a gate, not a comment.** A `true-vacuum` verdict obtained by varying
the Wilson-line phase at fixed geometry is not a statement about the vacuum of the theory — the
radius is a field too. Without the scope, an exported card reads as more than it measured. So the
scope is not prose: `_test_hierarchy.mjs` has a new harness with **four cases × three assertions**
(published angular minimum · false angular vacuum · no electroweak breaking · no branch located),
and each one checks that the verdict still answers the original question **and** that the scope
appears in the **JSON** card **and** in the **text** export. An export that loses the scope fails
the build.

### 2. A caveat in `data/su7_km25.json` was an overclaim, and it is out

It used to end: *«…and this is the only row whose `m_h` falls inside the 125–127 GeV window.»*
That is true by the **approximate** route and **false** by the **summed** one, and the two fall on
opposite sides. It now reads *«…the Higgs-mass window is decided by the summed potential (see
Hierarchy)»*, which is what the panel computes.

`build/drive.mjs` gained the harness that holds the panel to it — **nine assertions through a real
mouse**, and the load-bearing ones are:

- the anchor header names the **summed** potential as the window arbiter;
- the actual anchor spans **opposite sides**: `in_window == true`, `in_window_summed == false`;
- both routes are visible with their distinct values (`125.85` and `127.85 GeV`);
- **only** the summed flag can admit a true angular vacuum;
- an **unavailable** summed mass gives *window undetermined*, not a pass;
- and the three negative states stay distinguishable: *false vacuum* · *No electroweak breaking* ·
  *No small-phase branch located*.

That last triple is the point: three different reasons for "no" that a single flag would have
merged.

### 3. The Edition policy is amended, and the docs that still promised the old one are fixed

`DESIGN.md` carries the amendment of 2026-09-09: an Edition is cut **by need**, not per paper —
*«Ten records later none had been cut, which is evidence about the rule rather than about the
discipline.»* What makes a result checkable are the gate scripts and their archived receipts, and
those travel with every record, and since Part IX-A inside the arXiv submission itself.

**And `SITE.md` had not been updated, so it documented a file that does not exist.** In three
places it promised `/editions/part-vii-v1.0.html`, *«byte-identical to the one archived with the
paper, still on the site, still openable»*. `editions/` is **empty** — that Edition was never cut,
for any record. Fixed in all three: the tree now says *frozen copies, cut BY NEED — (empty: no
record has needed one yet)*, the paper-page Downloads row now offers *the gate scripts and their
receipts*, and the closing section says plainly what does **not** travel with a paper.

`src/site/home.html` says the same thing to the reader: the instrument is living and rewritten
often; what travels with a paper is its **evidence**, and what is kept alive is every URL a
published record points at.

### 4. `README.md`: two counters were stale

`1 964 checks` → **1 982**, and `157 driven through a real mouse` → **206**. The rest were current
and were verified rather than assumed: 30 on the site, 0 clipped boxes, 448 clean renders, nine
abandoned panels, twenty-seven panels.

### Left open

1. The **radius** direction is still not evaluated anywhere — the scope now says so, which is the
   honest floor, not a fix. A dynamical-radius verdict is a new module, not a new field.
2. `leaks.mjs`, `layout.mjs` and `extremes.mjs` remain on the `--browser` tier with the staleness
   fingerprint; today's run stamped it at 20:08.

---

> Earlier state at 2026-09-07.

## 2026-09-07 — the browser tier is a gate now, and the first unbuilt section gave three counters a subject

**Build green, 27 sections live and 1 listed and not built, `_test_howto.py` and `_test_app.mjs`
both green after being corrected rather than appeased.**

### Open item 2 is CLOSED, and here is the ruling

`leaks.mjs`, `layout.mjs` and `extremes.mjs` **are build gates**, in the only shape that survives a
real day: **not on every build.**

```
python build/build_app.py              fast; refuses the word GREEN if the tier is stale
python build/build_app.py --browser    runs the three and STAMPS what they saw
```

The reasoning, because the shape matters more than the answer. They need Chromium and about two and
a half minutes. A build slow enough to skip **gets** skipped, and then the gate is worse than
absent, because everyone believes it ran. The failure mode was never "too slow to run" — it was
**"I forgot"**, and a slow default build does not fix forgetting.

So `build/.browser_gate.json` records a **sha256 fingerprint of every source** the tier saw — not a
timestamp, so touching a file without changing it does not go stale and reverting un-stales it. A
default build compares, names how many files moved and since when, and ends on

```
BUILD GREEN (browser tier STALE — run: python build/build_app.py --browser)
```

Deliberately **not fatal to the build** and deliberately **fatal to the word "green"**: a stale
tier does its damage at publish time, not at build time. **Wiring `--browser` into the publish path
is the next step and is NOT done.**

Also fixed on the way: `build_app.py` died inside `print(r.stdout[...])` the first time a harness
went red, because the **parent's** stdout is cp1252 and cannot encode the `U+FFFD` its own UTF-8
capture had just inserted. A build that crashes while reporting a failure reports nothing. The
capture end of that pipe was fixed months ago; this is the other end.

### The first `ready: false` section, and the three counters it caught

`src/sections/cbclass_section.js` registers **Conjugate boundary conditions** as `ready: false`,
listed beside `bcclass` and `orbifold` on purpose — the section next to it is the contrast that
explains what is missing. The shell needed **no change**: `soon`, "not built yet", unclickable,
excluded from `decodeState`, and the footer already read the field.

The research is done and lives in the private working repo (five gates with receipts). The file's
header carries the results and, more importantly, the three reasons it is still `false`: no
`cbclass.mjs`, no `_test_cbclass.mjs`, and an **open question** — whether `Omega(0)` and
`Omega(pi R)` may be taken independent for a *conjugate* condition, which is what the ordinary
treatment does and is not verified for this one. The whole count is conditional on it.

Registering it gave three counters their first real subject, and all three were wrong:

| where | what it counted | now |
|---|---|---|
| `build_app.py` | `built` = files named `*_section.js` — its own comment warned about this number drifting | reads `ready: false`; prints "27 sections live, 1 listed and not built" |
| `_test_howto.py` | "every **built** section has a how-to entry" — ranged over all of them | exempts `ready: false`, **and the exempting half now has its own control, both directions** — an exemption nobody probes is a hole |
| `_test_app.mjs` | "no UNBUILT section smuggles in modules", `!s.modules` | it was right and the new file was wrong: `[]` is truthy in JS. The key is gone. This check had never had a subject |

### Left open

1. **`--browser` is not wired into the publish path.** That is where a stale tier does damage.
2. `src/modules/cbclass.mjs` + `_test_cbclass.mjs`, two independent routes — the only thing between
   here and `ready: true` that does not depend on anyone answering a letter.
3. Unchanged from 2026-09-04: the sweep filtering on the **vacuum** content rather than the
   symmetric point's; the Higgs mass from V″ with its normalisation anchored; and `sp5ZeroModes`
   hardwiring η₁ = +1.
4. Whether the Kubo–Lim–Yamashita eq. (35) reading goes to C. S. Lim has not been started.

---

> Earlier state at 2026-09-04 (second pass of the day).

## 2026-09-04 (second) — the twenty-four errors had four sources, and none of them was a section

**Build green across 36 harnesses, 1 919 checks; `drive.mjs` 157/157; site 28 ok; `layout.mjs` 0 to
fix; `extremes.mjs` 432 clean renders; `leaks.mjs` nothing grows; console 0, in the standalone and
in the site's copy. STILL NOT DEPLOYED — the decision is below, not the blocker.**

### THE FIRST THING TO KNOW: the baseline was measured, and the answer was "not yours"

The previous pass could not say whether its 24 console errors were new, because the comparison run
was the `git stash` that went red. A worktree at `90a9b4a` — build, shoot, count — says **24 there
too**. Pre-existing, and the papers section never touched a tower. That is the whole content of the
first open item, and it took four minutes; it should have been the first thing done, not the
handover.

### The instrument the measurement needed: `build/leaks.mjs`

`shoot.mjs` prints the message of an exception and drops the stack. Printing the whole
`exception.description` named the line in one run: `predict_section`'s **`resize` listener** calling
`_tower` on a canvas that was gone. But that is one locus and the shape is a class, so the question
was made measurable instead of chased: **walk the rail twice and ask the browser, through
`DOMDebugger.getEventListeners`, how many handlers hang off `window` and `document` after each
pass.** The claim it gates is one sentence — *the second walk must add none* — and it found three
more sources than the console did.

At `90a9b4a`:

```
on load        window   4      after walk 1   41      after walk 2   78      27 errors
resize 5→8 · pointerup 11→22 · pointercancel 11→22 · mousemove/touchmove/mouseup/touchend 3→6
```

Now: `4 → 17 → 17`, nothing grows, 0 errors. **+37 listeners per walk of the rail, from four
places, and only one of them ever threw anything.**

### The four, and they are four spellings of one mistake

- **`predict_section`'s `resize`.** The one that threw. `init` runs on every mount, so the listener
  survived the mount — and it guarded on `this._P`, **the model, which persists**, rather than on
  the canvas, **which the shell replaces with `innerHTML` the moment the reader leaves**. It was
  also redundant: `app.js` already re-renders every section on resize and `render` ends by calling
  both `_tower` and `_reach`. Deleted, and both functions now return when their canvas is not
  there — *a guard in the caller is a hypothesis missing from the function*, and this one was wrong
  for every caller that was not `render`.
- **`tower3dControl`.** Four `window` listeners **per call**, and `spectrum5d` calls it from
  `render`, which runs on every change of the model. The three moving handlers are now installed
  once for the page over a single record of what is under the pointer; the per-canvas ones stay as
  property assignments, which a replaced node takes with it.
- **`attachSurface`.** `pointerup`/`pointercancel` per attach — eleven panels, so twenty-two after
  two walks. It has had a `detach()` since it was written and **nobody has ever called it**. One
  pair for the page now, over a registry that drops a canvas the shell has replaced rather than
  calling it.
- **`mountFibrePanels`.** A `resize` per attach. A flag on the pair does not fix it, because
  `bcclass` and `orbifold` build their pair **inside `init`** — a new object every visit. The
  registry is keyed by the id of the plan canvas instead: the newest instance owns the ids, which is
  also the only one with anything to draw.

`torus_panels` had the same shape with a comment above it that said *"wired once"*. It was only a
comment until something counted. Its `dragMap` moved onto `P` at the same time: wire the ender once
and leave the flag local and every drag after the first mount never ends.

### And the towers had never been dragged

Both tower canvases say *"drag to turn"* and no gate had ever turned one — the caption was the only
evidence the feature existed, which is a bad place to be on the day you rewrite the wiring under it.
`drive.mjs` 153 → **157**: each tower dragged through the DevTools Input domain, then the section
left and re-entered and dragged again, because the precise way this change could break the feature
is a stale closure that keeps the FIRST canvas. Two failures paid for on the way in: a press
dispatched at coordinates below the window lands on nothing (scroll it into view **before** reading
the rectangle), and `registry.js` hands the shell a **spread copy** of each section, so `this` in
`render` is the copy and `_towerState` does not live on the module's own object.

### Left open

1. ~~**NOT DEPLOYED.**~~ **DEPLOYED**, same day, on Carles' go: `ghu-explorer` **a03beaf** carries
   this pass and the papers one. Both pushes done (`ghu-lab` 1e9126e). The site also gained the
   changelog entry this pass needed — `changes/2026-09-04-what-the-page-keeps-after-you-leave-a-section.md`
   — which is why `ghu-lab` has a second commit after the fixes: the deploy copy is built from
   `changes/*.md`, so an entry written after the build does not travel.
2. `leaks.mjs` is run by hand, like `layout.mjs` and `extremes.mjs` — it needs Chromium and about a
   minute and a half. It is the cheapest of the three; whether any of them becomes a build gate is
   still Carles' call.
3. Unchanged: the sweep filtering on the **vacuum** content rather than the symmetric point's; the
   Higgs mass from V″ with its normalisation anchored, which `sun5dHessian` and the KLY rows have
   most of the machinery for; and `sp5ZeroModes` hardwiring η₁ = +1, so a lone bulk scalar at
   (η₀, η₁) = (+,−) cannot be written.
4. Whether the Kubo–Lim–Yamashita eq. (35) reading goes to C. S. Lim has not been started.

## 2026-09-04 — four published models against one engine, and one of their equations differs

**Build green across 36 harnesses, 1 919 checks; site 28 ok. NOT DEPLOYED — see "left open" below.**

### What was built

`src/modules/papers.mjs` + `_test_papers.mjs` (114 checks) + `src/sections/papers_section.js`, the
new section **Paper models**, sitting immediately after the SU(N) builder because its one action is
to *write* the builder's model. Four published 5D gauge-Higgs models taken off their own pages,
with **28 anchors**: 24 reproduced, 1 differing, 3 outside this engine and saying which
representation or which file they would need.

| model | letters | phases | anchors |
|---|---|---|---|
| Kubo–Lim–Yamashita SU(3), `Kubo:2001zc`, hep-ph/0111327 | (1,0,0,2) | 1 | 8 same, 1 differs |
| Kawamura SU(5), `Kawamura:2000ev`, hep-ph/0012125 | (2,3,0,0) | 0 | 7 same |
| Burdman–Nomura SU(6), `Burdman:2002se`, hep-ph/0210257 | (2,3,0,1) | 1 | 6 same, 2 outside |
| Haba–Hosotani–Kawamura SU(5), `Haba:2003ux`, hep-ph/0309088 | (2,3,0,0) | 0 | 3 same, 1 outside |

The three new sources are in `cite.mjs`, every field verified against INSPIRE
(`api/arxiv/<eprint>`), with the titles **as printed on the papers' own first pages** rather than
INSPIRE's ASCII-folded forms. `sun5dHessian` is new in `sun5d.mjs`: the exact analytic curvature of
V, which is also half of the standing "Higgs mass from V″" item.

### THE FIRST THING TO KNOW: the HANDOFF list had a paper that does not exist

The item said *"Hosotani–Kobayashi SU(5)"*. `Hosotani:2008by` (arXiv:0812.4782) is **SO(5)×U(1) in
Randall–Sundrum**, not SU(5) on S¹/Z₂, and this engine cannot touch it. Kawamura hep-ph/0012125 was
substituted — the canonical SU(5) orbifold GUT, which `brane.mjs` already cites. And the same list's
first item, *"the SM cell at the vacuum"*, was **already done** at commit `1e2dd4e`: `smCellNear`
exists and dossier, predict, yukawa and the archived scan all use it. A carried-over list is a
claim like any other and this one had two stale entries out of four.

### The result: Kubo–Lim–Yamashita eq. (35)

Their eq. (35), the Higgs mass-squared at their α = 0 vacuum, reads **(9 − N_f)** where their own
eq. (33) differentiates to **(9 − 2N_f)**. Four things make it a reading and not a guess:

- the same second derivative at their **other** vacuum reproduces their eq. (39) **exactly**, for
  every N_f — so the machinery and the normalisation are right;
- at **N_f = 0** eq. (35) agrees, which pins the prefactor 3g₄²ζ(3)/(64π⁴R²) and leaves the
  fermion term as the only thing in question;
- their **eq. (34)** is an independent witness: exact with the 4N_f of eq. (32), and wrong by a
  factor of three with a 2N_f;
- it is arithmetic on their own eq. (33): V″(0) = π²ζ(3)(18 − 4N_f).

**Nothing in their paper moves.** α = 0 is the vacuum only for N_f ≤ 1, and both readings give a
positive mass there. The difference first bites at N_f = 5, where ours makes α = 0 a local maximum
and theirs a minimum — past the N_f ≥ 2 at which α = 1 is the global vacuum anyway. Read off the
**rendered page** with PyMuPDF at 260 dpi, not a text extraction, because this house spent
2026-08-30 proving a correct published formula wrong on a delimiter that extraction dropped.

Their eq. (34) separately needs its printed lower limit **n = 1 read as n = 0**: with n = 1 the
closed form is ~222× too small. The sign, which is all their argument uses, survives either way.

Whether any of this goes to C. S. Lim is Carles' call and has not been started.

### Two conventions, marked rather than hidden

- **Chirality labels are mirrored.** Their eq. (28) puts the singlet in ψ_R and the doublet in ψ_L;
  we return the opposite. Only the *relative* chirality is physical — the absolute labels follow
  the γ₅ sign in their eq. (1), which is the opposite of `spectrum5d.mjs`'s — and the potential,
  which cannot see γ₅, pins η = +1 either way and comes out exact. The anchor compares the pair.
- **The split of η into (η₀, η₁).** For a hypermultiplet only the PRODUCT is physical, which is why
  Burdman–Nomura's eqs. (38) AND (39) — ten parity assignments, both halves of one field — both
  fall out of `{ rep: "anti", eta: −1 }` with nothing else set.

### Three traps paid for this pass

- **The inliner's collision guard fired**, correctly: `papers.mjs` declared its own `ZETA5` and
  `bcclass.mjs` already had one. It imports it now. A constant declared twice can drift in one of
  the two places.
- **`ctx` had no way to change section**, so a "load this model" button was a button that appears
  to do nothing — the panel it changes is elsewhere on the rail. `ctx.go(id)` added to `app.js`,
  the same two lines the rail already performs, refusing an id that is not built.
- **A `git stash` to measure a baseline left the tree half-reverted and the build RED.** Recovered
  with `stash pop`, nothing lost, but the measurement never happened. Do not stash a working tree
  to run a comparison build; build the baseline in a worktree or not at all.

### Left open, and this is what the next session starts on

1. ~~**`shoot.mjs` reports 24 console errors**~~ **DONE 2026-09-04 (second pass)** — measured
   against a clean worktree at `90a9b4a` (pre-existing, as suspected), traced to four leaking
   registrations rather than one, fixed, and gated by the new `build/leaks.mjs`. Original text:
   **`shoot.mjs` reports 24 console errors** — `TypeError: Cannot read properties of null (reading
   'parentElement')`, one per section switch, from `tower3dControl` in `src/view/tower3d.js`, which
   adds `window` mousemove/touchmove/mouseup listeners on **every render and never removes them**;
   the stale closures then redraw a canvas that is gone. It is almost certainly **pre-existing and
   not from this pass** — nothing here draws a tower — but that was NOT measured, because the
   baseline run is the stash that went red. **Measure it first** (a clean worktree at `90a9b4a`,
   build, shoot, count), then fix `tower3dControl` to register once or to remove its listeners.
2. **NOT DEPLOYED.** `ghu-lab` is committed and pushed; `ghu-explorer` has NOT received this. Do
   not publish until (1) is settled — and remember it is **two pushes, not one**.
3. ~~`build/layout.mjs` and `build/extremes.mjs` have not been run on the new section.~~ **DONE
   2026-09-04 (second pass)**: `layout.mjs` 0 to fix and 16 boxes that scroll, none of them the
   papers table; `extremes.mjs` 432 clean renders. Original text: `build/layout.mjs` and
   `build/extremes.mjs` have not been run on the new section. They need
   Chromium and ~7 minutes each, and the section ships a wide five-column table.
4. Unchanged from before: the sweep filtering on the **vacuum** content rather than the symmetric
   point's (stages 1–3 of `sweep5d.mjs` all read `sun5dBlocks` of the written boundary condition,
   and the cheap prefilter is **not** a superset — Hosotani reorders as well as breaks, so a model
   whose vacuum has SU(3)×SU(2) can be thrown out by a filter applied where it does not sit); and
   the Higgs mass from V″ with its normalisation anchored, which `sun5dHessian` and the KLY rows
   now have most of the machinery for.
5. Observed and not acted on: `sp5ZeroModes` takes one `eta` and hardwires η₁ = +1, which is right
   for a Dirac fermion or a hypermultiplet (only the product is physical) but means a **lone bulk
   scalar** at (η₀, η₁) = (+,−) cannot be written. Not a defect for any model in the registry;
   worth deciding before somebody hits it.

## 2026-09-03 (fourth) — what a reader sees, and what no gate could see

A reader looked at the deployed page and one table ran off the edge of its card. That is the whole
origin of this pass, and it turned into two new tools and eight real fixes. **Build green across 35
harnesses, 1 805 checks; `drive.mjs` 153/153; site 28 ok; `layout.mjs` 0 defects and 0 boxes that
need a drag; `extremes.mjs` 416 clean renders, nothing found.** Deployed and verified on the served
copy.

### THE FIRST THING TO KNOW: `ghu-lab` HAS A REMOTE AND IT MUST BE PUSHED

`origin` is `github.com/karlesmarin/ghu-lab`. The brane commit sat local while `ghu-explorer` was
pushed, and an outside reviewer then read the **public** source, found it a commit behind, and
reported three defects that had already been fixed — which cost a verification pass to refute. Push
both repositories, every time. The public source is the artifact a reader audits.

### The layout defect, and why nothing had ever seen it

One CSS declaration, and it was the right one in the wrong place:
`.card table{display:block;max-width:100%;overflow-x:auto}` — the rule that lets a wide table scroll
inside its card instead of widening it — **lived inside `@media(max-width:959px)`**. Above 960 px a
table that did not fit pushed its card out and the columns past the edge were gone: **eleven boxes
across four sections**, and on `anomalies` and `escape` the whole page scrolled sideways. It is
unconditional now. Then three tables still wanted a horizontal drag, which is a scrollbar standing
in for a decision: the SU(7) catalogue **moved out of the two-column grid to full width** (seven
columns and a 560 px plot do not fit in half a page), and the pre-registered sixth row and the
T²/Z₆ census got abbreviated headers.

**`build/layout.mjs` is the new instrument, and it is the point of the pass.** It walks every
section at several widths and in every state a reader can put it in — how-to open, each help bubble
open, the demo driving — and separates three cases that look alike and are not: a box that
**scrolls** (fine), a box that **clips** (a column is simply gone — a defect), and a box that
**truncates with an ellipsis**, which is a design and passes only if it carries its own text in
`title`. The header model line is the third kind; it now sets `title` at the same moment it sets
the text, and `brSummary`'s line was shortened, because the words were the part a reader loses.

**`build/extremes.mjs` is the second one, and it answers a different question.** The harnesses check
the mathematics against outside computations; this drives the states **no gate visits** — every
family cleared, one multiplet, every slot at its ceiling, boundary conditions at the corners of the
block simplex, at 1440 px and at 380 px — and looks for the six ways a template literal says it was
handed something it did not expect, for a section that rendered nothing, and for a verdict box that
ran and decided nothing. It found **five verdict boxes holding the dash they were built with**, in
`census` (two), `relations` and `hierarchy` — and the page's own footer says a verdict is *"said out
loud with its reason — never an empty cell"*. Each now says what it is waiting for.

**And two of those five fixes did not work the first time, for the same reason as each other:** the
caller returned before the code ran. `census.render` bails to `_empty` whenever the lattice is not
built — which is every arrival — and `_lead` returns early for a content that breaks nothing, so the
α caveat vanished in exactly the one state where the page has no number at all. `_gapBox` is its own
call now. **A guard in the caller is a hypothesis missing from the function, and this house has now
paid for that shape four times.** `drive.mjs` gates the rule on the real page for all 26 sections.

### Two real bugs from an outside review, and three claims that did not reproduce

Carles pasted a second external review. **Two findings were real:**

- **A cleared model did not survive its own permalink.** Every family opens on its anchor, so
  `clear` is the one edit that empties a family's parameter — and the encoder wrote nothing for an
  empty family, while an omitted key correctly means *leave this family alone* (an old link written
  before the family existed). So you cleared the model, copied the link, opened it, and the anchor
  came back. A cleared family now writes `group=` and the decoder keys on `hasOwnProperty`, not on
  truthiness. Both meanings are driven in `drive.mjs`: an old link still opens on the anchor, a
  cleared link still opens empty.
- **`onAnchor` compared three of seven dials.** Representation, parities and multiplicity — while
  the interface moves η, the role, the gauge seed and the brane. The published row's caveat stayed
  attached to numbers that were no longer its. It compares every dial now; the seed and the brane
  are driven, and η/role are covered by the signature but have no visible effect today because the
  only family with η controls (`su4_ahmn`) has an anchor with no caveat.
- **The head of the page was stale** — *"one model, every section"*, *"one bulk model"* — because
  nothing had ever read it: `_test_site.py`'s head gate skips `app/index.html` by name. `_test_app.mjs`
  reads it now, and asserts the **claim** rather than a count so it cannot go stale again.

**Three claims did not reproduce, and the reason matters more than the claims.** The review said
`app_shell.html` still contained "Two models, not a framework" and "only the result card as JSON"
so a clean build must be RED; that the deployed app showed those sentences; and that the home page
said the code is MIT. All three are false against the current source **and** against the deployed
copy — `grep` on `app_shell.html`, on the served `app/index.html` and on the served `index.html`
returns nothing for any of them, and the build was green throughout. Even `origin/main` at
`9baf017` already had the corrected sentence. The reviewer had read a cached view, which the stale
remote made plausible. **Verify a pasted report against the tree and the served copy before acting
on it** — three of five items here were already done, and the two that were real were worth the
whole pass.

### One small thing observed and deliberately not changed

`build_site.py` sorts the changelog by `(date, filename)` descending, so **within one day the order
is alphabetical and therefore arbitrary** — today's two newest entries land at the bottom of the
twelve dated 2026-09-03, and the home page's "What has moved" block did not change when they were
added. It is consistent rather than broken (the other twelve are in arbitrary order too, and every
entry carries its date), and giving entries a real intra-day order would reshuffle a published page
for a cosmetic reason. Carles' call if it ever matters; a `seq:` field in the front matter would be
the smallest fix.

### Still on the list

Unchanged in order: the SM cell at the vacuum; a paper-model loader with anchors (Burdman–Nomura
SU(6), Kubo–Lim–Yamashita SU(3), Hosotani–Kobayashi SU(5), HHK's own SU(5)); the sweep filtering on
the VACUUM content rather than the symmetric point's; and the Higgs mass from V″ at the minimum with
its normalisation anchored to a published number. **Opened by this pass**: the brane gate is at the
symmetric point (the local groups do not move with the Wilson line but which modes are massless
does); and `layout.mjs`/`extremes.mjs` are run by hand, not by `build_app.py` — they need Chromium
and about seven minutes each, so the decision to make either of them a build gate is Carles'.

## 2026-09-03 (third) — the apology in the anomaly panel becomes a control

The first item on the list this file handed over — *brane matter that pays the ledger, with the
boundary-mass matching gate of Part I* — is done. `src/modules/brane.mjs` +
`src/sections/brane_section.js` + `_test_brane.mjs` (46 checks). **Build green across 35 harnesses,
1 802 checks; `drive.mjs` 144/144; 26 sections; console clean.**

**WHY IT IS A SECTION AND NOT A SECOND LEDGER.** "Anomalies" has always ended in a sentence that
was an apology: a non-zero row is not a verdict, because every model of this kind carries brane
fields and Komori–Maru say right after their eq. (76) that one introduces the 4D fermion *conjugate*
to each unwanted zero mode. Here that sentence is a control the reader moves, and the same choice
is held to **two** verdicts at once — the bill, and what stays massless.

**THE FOUR FACTS IT IS BUILT ON.**

- **A brane field is a representation of the LOCAL group.** At y = 0 only P₀ acts, so the symmetry
  is the commutant of P₀ alone, S(U(n₊₊+n₊₋) × U(n₋₊+n₋₋)); at y = πR it is P₁'s. Written as a
  two-block **frame**, so the ledger, the U(1) generators and the charge of a piece are the same
  routines as everywhere else on a coarser partition of the same N indices. The anchor is the one
  everybody knows: Kawamura's SU(5), which in letters is [3,2,0,0], keeps the **whole SU(5)** at
  one fixed point and only SU(3)×SU(2)×U(1) at the other.
- **So a conjugate arrives in a package.** A local irreducible splits into several pieces of the
  unbroken group, so "add the conjugate of that mode and stop" is not an instruction anyone can
  follow. `brPartnersFor` lists the candidates and what each drags in.
- **Its abelian charge is FREE.** A representation of SU(a)×SU(b)×U(1) may carry any rational
  charge under that U(1); shifting it moves the weight along one Cartan direction, so every U(1)_c
  charge shifts by a fixed rational — `brShiftDirection`, exact, with the property Σ_c T(c)·dir_c = 1
  gated on every boundary condition that has a local U(1). `anomaly5d.mjs` gained an optional `dq`
  on a piece for this, applied after conjugation, `null` for every bulk piece.
- **AND THE SAME FIELD CANNOT ALWAYS DO BOTH JOBS.** The mass term needs one specific charge; the
  anomaly wants another. Move it to pay the bill and the mass goes away. That is the section's real
  content and it is a check: same representation, charge moved by one, lifts nothing.

**PART I's GATE, TRANSPLANTED.** `BOUNDARY_MASS_PROGRAM.md` states it for the 6D model and the
statement is dimension-blind: in a fully left-handed convention a mode in r_q pairs with a localised
Weyl in r̄_{−q}, and — "test de rango, no de conteo" — what survives is |difference| in **each class
separately**. A class here is the representation under every block AND all its U(1) charges;
`smUnder` from `smcell.mjs` names the representation (with Λ²3 = 3̄, Λ²2 = 1, S²2 = 3 already in it)
and `brCanon`/`brBar` add the one thing naming does not need and pairing does: a real representation
is its own conjugate, Λ²4 = 6 among them.

**THE CONTROL THAT HOLDS THE FILE UP, and it is the argument for the design.** A paired class and
its conjugate are vectorlike, so the anomaly of what SURVIVES the mass gate must equal the anomaly
of everything that entered it, row for row. A rank test over class keys and an exact rational ledger
agreeing on **8 190 models** of SU(3)…SU(6) — and they can only agree if the keys really are
conjugate. The gate lifted something in 6 972 of them, so it is not a control that never fires.

**AND A DECOY THAT MUST DISAGREE.** The same gate on keys that ignore the charges **over-lifts on
89 models** — Part I's warning, as a number — and **under-lifts on 166**, which is the half that is
easy to miss: a real representation carrying opposite charges is one blind key equal to its own
conjugate, so the blind gate skips a pairing the real one makes. They agree on 445.

**PART VI's QUESTION FOR ANY MODEL.** `brSolveCharges`: the pure non-abelian cubes do not see the
charges, U(1)×[SU(n)]² and U(1)×[grav]² are **linear** in them, U(1)³ is cubic. So the linear block
is solved exactly (`smSolve`) and the cubic ones are evaluated at the answer and reported **apart** —
paying the linear channels does not make a model anomaly-free and the solve refuses to say it does.
The columns are obtained by evaluating the ledger at Δ = 1 and then the assumption that made that
legal is checked at Δ = 2. Worked case in the harness: SU(5) [3,2,0,0] with a 5 and a 10 owes
3/5, −3/5, 12/5, −12/5; a 3 and an S²3 on the broken brane force **−8/15 and −2/15**, unique, with
two cubic channels left standing.

**TRAPS PAID THIS PASS.** (1) `brPartnersFor` searched one chirality, which silently halves the
menu — a right-handed Weyl in S is a left-handed one in S̄ and only one of the two carries the
conjugate. (2) The first version of the decoy asserted the blind gate only ever over-lifts; it also
under-lifts, and the assertion was the wrong claim rather than a broken gate. (3) A check written as
`… || true` went in and had to come out: the direction now has a falsifiable property instead.
(4) `drive.mjs` clicked at coordinates three screens below the window — `getBoundingClientRect`
answers for an element that is nowhere near the viewport, so the real mouse landed on nothing and
every verdict below stayed where it was. It scrolls into view and asserts the button is reachable.
(5) Two tables overflowed their half-width cards; the fix was shorter headers and merging the
"brane" column into the representation cell, and the local block names lost their spaces
("P₀=+", not "P₀ = +") because that is where they wrapped.

**THE SHOOTER AND THE DRIVER BOTH TOUCH IT.** `VARIANTS.brane` loads Kawamura's SU(5), takes the
partner **the panel itself offered** and shoots that — otherwise the branch that is the whole point
renders for nobody, since the builder's default model has no bulk fermion at all — and then presses
`#brReset`, because this section writes into the shared model and an unrestored variant would
silently change every screenshot taken after it. `drive.mjs` drives the same click with a real
mouse and checks that **both** verdicts move, that the control chip is green on the page and not
only in the harness, and that the two local groups do **not** move, because matter cannot change a
commutant.

**Still on the list, unchanged in order**: the SM cell at the vacuum; a paper-model loader with
anchors (Burdman–Nomura SU(6), Kubo–Lim–Yamashita SU(3), Hosotani–Kobayashi SU(5), HHK's own SU(5));
the sweep filtering on the VACUUM content rather than the symmetric point's; and the Higgs mass from
V″ at the minimum with its normalisation anchored to a published number. **And one this pass
opened**: the brane gate is at the symmetric point — the local groups do not move with the Wilson
line but which modes are massless does, and pairing the vacuum's content against brane matter is a
longer computation. The page says so rather than implying otherwise.

## 2026-09-03 (later) — the content at the minimum, and the three lines stop moving

The gap the morning's dossier named as the sharpest — every line except the depth and position of
the minimum read at the *symmetric point* — is closed. `src/modules/vacuum5d.mjs` reads the
group, the massless content and the anomaly ledger **at the minimum**, and the dossier tags them
with the same measurement as everything else: **invariant on all 86 multi-member classes of
SU(4)…SU(7), two bulk contents, 81 located and 5 declined for carrying three phases or more.**

**THE PHYSICS, IN THREE LINES.** Gauge the constant A_y away and the reflection about y = πR
becomes **P₁′ = W⁻¹P₁** (Hosotani; HHK §2). A massless 4D mode is a vector fixed by both P₀ and
P₁′ — for unitary P₁′ the linear term of a + b·y dies outright, b ∈ ker(U′−1) ∩ ker(U′−1)^⊥. So
the content at twist (ε₀, ε₁) is a joint eigenspace, and the unbroken group is the commutant of
{P₀, P₁′} = S(∏ U(m_i)) over the irreducibles of ⟨P₀, P₁′⟩: four one-dimensional letters and one
two-dimensional D(cos πt) per angle at which a pair is rotated. At a symmetric point that is the
parity rule of a **class-mate**; strictly inside it is the Hosotani mechanism, which no member of
the class can show. An A-pair at θ and a B-pair at φ carry the same irreducible when θ = 1 − φ
(a B-pair's P₁ is −σ₃), and two pairs at one angle give an SU(2) the symmetric point never had.

**THE FRAME.** `anomaly5d.mjs` is now written over a *frame* — blocks with a `size` and a `dim` —
and `an5Frame(b)` (four letters, dim 1) is its first instance; `an5LedgerOnFrame` is the ledger,
`an5LedgerFromPieces` is that with the four-letter frame, output unchanged character for
character. A rotated pair is a block of dim 2 with the same group theory. `an5PieceDim` is
exported so `vacuum5d.mjs` counts with the same routine.

**TWO ROUTES AND A DECOY.** `vac5Rep` gives the pieces by representation theory (letters twist
into letters, D(c) → D(±c), S²D(c) = (+,+) ⊕ D(2c²−1), Λ²D(c) = (−,−)); `vac5Direct` builds
ρ(P₀), ρ(P₁′) on fund/adj/anti/sym and counts by elimination. `_test_vacuum5d.mjs` (27 checks)
holds them to each other on 880 cases including three phases, and at θ = 0 / θ = 1 holds the
result to `sp5ZeroModes` + `an5Ledger` of the boundary condition and of its class-mate on every
one-phase BC of SU(4)…SU(7) with three contents. The decoy — reading the KK families at n = 0 —
says TWO massless vectors for SU(2) at θ = 1 where there is one (W = −1 is central); the Cartan
direction is not massless at a broken vacuum, it mixes into the W of mass θ. The harness requires
the decoy to disagree.

**WHAT IS STILL NOT SAID, and it is on the page:** scalars are tree-level flat directions; "at an
end" and "same angle" are decided to 10⁻⁶; the minimum is the grid minimiser's and one or two
phases. `drive.mjs` clicks the class-mate and checks the group at the minimum does not move
(115/115). **Build 1 665 checks green across 30 harnesses; 24 sections; console clean.**

**THE TOWER AT THE VACUUM, built the same afternoon.** `vac5Tower` reads the KK spectrum of any
field at the minimum off the eigenvalues of ρ(P₁′P₀) — Θ = 0 for (+,+)/(−,−) letters, ½ for
the other two, ±t/2 per pair, differences for the adjoint and sums for the tensors — with the
Θ = 0 eigenspace split by the joint counts (even: n ≥ 0, the massless; odd: n ≥ 1) and Θ = ½
as n + ½. `vac5Ladder` gives every field's lightest state in units of the lightest massive
vector, the W. Two controls: the Θ = 0 odd part and the Θ = ½ count equal the joint counts of
the OTHER twists, and the tower multiset, weighted by HY's d.o.f., reproduces `sun5dV` between
any two points to 1e-9. The spectrum section prints the table under its families (which stay:
they are the potential's multiset, wrong only at the lowest level of the adjoint and the
symmetric tensor); the dossier gains `vacMW` and `vacLadder`, invariant on the class. **Where
the W lives decides the ratio**: SU(3) [2,0,0,1] has the W letter⊗pair at t/2 and the symmetric
tensor's pair⊗pair state at t = 2 m_W (the top of the lore); SU(2) has only the pair⊗pair W at
t, so the same state sits at 1 m_W.

**THREE PHASES AND MORE: restarts, labelled.** `sun5dMinimumRestarts` (in `sun5d.mjs`) descends
from every symmetric corner and a reproducible LCG batch of random starts, keeps the deepest and
reports `hits`/`distinct`/`starts`, `certified: false`, `method: "restarts"`. Held to the grid
where the grid exists: 222 (BC, content) cases of SU(4)…SU(6), same depth to 1e-9, ≥ 10 starts
reaching it in every case. The dossier and the spectrum section fall back to it above two
phases, every line reading it carries "(restarts, not certified)", and the five three-phase
classes of SU(4)…SU(7) that declined in the morning are located and invariant now: **all 86.**

**A THIRD ROUTE, IN SAGE.** `tools/vacuum5d_sage_control.py` builds P₀, P₁′ and the four
representation matrices in SageMath (docker `sage_pacemaker`, `sage -python`, and
`MSYS_NO_PATHCONV=1` from Git Bash or `/tmp` becomes a Windows path) and recomputes the joint
counts and the folded angles of ρ(P₁′P₀) on ten (BC, θ) cases: **200 of 200 agree** with
`vac5Count`/`vac5Tower`. The first run showed 39 mismatches, all Sage's: RDF `rank()` counts the
1e-16 pivots cos(π)/sin(π) leave, giving nullities too small and once negative; SVD with a
tolerance fixed every one. The angles had agreed from the start.

**AGAINST THE DATA, third pass of the day.** `src/kernel/experiment.mjs` holds the measured
numbers with source, URL and read date (m_W PDG 2025 world average 80.3692 ± 0.0133 GeV — NOT
CDF 2022; m_h, m_t PDG 2024; CMS full-Run-2 dijet: colorons 6.6 TeV, q* 6.3, Z′ 2.9; ATLAS
Z′_ψ 4.5 TeV; CMS-EXO-24-011 contact scales 17/37 TeV; Super-K p→e⁺π⁰ 2.4e34 y). `vac5Confront`
turns m_W·R into 1/R and the ladder into GeV, and holds the first KK level against the coloron
bound **with the hypothesis in the sentence** (colour in the bulk). The W that sets the unit is
the lightest vector STRICTLY INSIDE the tower; a symmetric vacuum says nothing sets its scale.
Dossier group "Against the data" (two lines, invariant on all 86 classes); the spectrum section's
ladder gets a GeV column and the verdict. The harness refuses an experiment entry without a
source or a date. Not done, on purpose: quark identification, hypercharges, sin²θ_W, m_h from
V″, proton rate — each needs the SM cell at the vacuum or an anchored normalisation.

**THE STANDARD-MODEL CELL, fourth pass.** `src/modules/smcell.mjs` + `_test_smcell.mjs` (20
checks). Colour = a block of size 3, weak = a block of size 2, Y solved EXACTLY (rationals, own
Gaussian elimination `smSolve`) on the pieces offered as Q, uᶜ, dᶜ, L, eᶜ; largest assignment
kept, missing fields named, exotics listed as (colour, weak)_Y; sin²θ_W = tr T₃²/(tr T₃² + tr Y²)
when Y is fixed. **Read at the symmetric point NEAREST the vacuum** (`smCellNear`: phases rounded
to 0/1, distance printed, blocks the vacuum breaks named) — the vacuum breaks SU(2)×U(1), so
asking at the minimum would refuse every realistic model. Anchors: 3/8 on SU(5) [3,0,0,2],
[2,3,0,0] and SU(6) [3,1,2,0]; the full cell + A_y Higgs doublet (Y = ½) on SU(6) [3,1,2,0]
with fund±, anti±; the absence: on SU(5) [3,0,0,2] no two-rep content has Q or dᶜ at 3/8 (13
contents show a Q by bending Y). **Two traps met:** 2̄ ≅ 2 for SU(2) (else L is never found), and
Λ²3 = 3̄ (else uᶜ is never found). Dossier group "The Standard Model", three lines, invariant on
all 86 classes. `an5PieceData`/`an5PieceCharge` exported from `anomaly5d.mjs` for it.

**THE SIMULATOR AND THE SCAN, fifth pass.** `src/kernel/running.mjs` (one-loop SM running,
PDG 2024 MS-bar inputs in `experiment.mjs`), `src/modules/predict.mjs` + `predict_section.js`
("Simulator", 25th section): 1/R from m_W, m_H from the curvature via **HHKY hep-ph/0401183
eq. (22)**, m_H² = (3g₄²/32π⁶R²)·∂²(V/C)/∂a², g₄ = g₂(1/R), sin²θ_W embedding vs running, towers
in GeV; a turnable 3D tower landscape and a search-style reach plot; **no event simulated**.
**Anchor**: HHKY Fig. 1 content on SU(3) [1,0,0,2] — their a = 0.058 → ours 0.0583, their
m_H R/g₄ = 0.031 → ours 0.0306, their eq. (20) to 1e-9 (`_test_predict.mjs`, 11 checks;
`_test_running.mjs`, 10). Name trap: `predict` collides with `eta.mjs`; it is `predictModel`.
**The scan** (`tools/scan_cells.mjs`, 42 380 models, 11 min; `scan_predict.mjs`; `scan_map.py`;
results in `data/scan_2026-09-03/`, the 25 MB JSONL is regenerated, not stored): 304 full
generations, 148 with a Higgs doublet, ALL owing at the minimum; 62 theories with a W, 1/R from
0.32 to 2.11 TeV (none clears CMS 6.6 TeV), m_H 10–47 GeV; sin²θ_W ∈ {3/8, 21/44, 3/92, 3/20};
1 332 vacua break colour. The little hierarchy as a number over the space: t never below 0.038,
6.6 TeV needs 0.012 → large multiplicities, which is where the published models live.

**Deep-read this pass:** Part VII §2 (the KM25 dictionary carries an unresolved residual, ratios
1.03–2.08 on α; every absolute 6D scale carries it) and §6 (m_h = K√F″/α, K = (√3/2π³) m_W g₄);
HHKY 2004 §3 (their SU(3)_W model, eq. (20) height difference, eq. (22) dictionary, eq. (25)
numbers) — the 5D dictionary reproduces HHKY and does not carry Part VI's 6D residual.

**FERMION MASSES AND THE PICTURES, sixth pass.** `src/modules/yukawa.mjs` + `_test_yukawa.mjs`
(11 checks): the Wilson-line mass of every component of every cell field. Eigenvectors of the
twisted translation: unpaired letters at Θ = 0 or ½, each rotated pair at ±t/2 via
(e_i ± i e_j)/√2; tensors add, the adjoint subtracts, ηη′ = − shifts by ½. **THE TRAP, and it
cost the first version:** a vacuum eigenstate is NOT a component of one near piece — e₊e₋ on a
symmetric tensor is (e_ie_i + e_je_j)/√2, half in (+,+)(+,+) and half in (−,−)(−,−). Attribution
is by squared overlap; weights sum to 1 per state, to the dimension per piece, and to
`vac5Count`'s left+right massless counts (the harness's control, 40 cases). **Anchors (CCP
hep-ph/0510366):** fundamental's paired component at m_W ("m_q → m_W", §3); symmetric tensor's
pair diagonal at 2 m_W ("at tree level m_t = 2m_W", §5). Verdict on the page: charged lepton at
80.4 GeV against τ = 1.777 GeV — the Yukawa problem as a number. Missing on purpose: bulk masses,
brane mixing, boundary kinetic terms.

`src/view/tower3d.js` is ONE renderer for both sections (spectrum in 1/R, Simulator in GeV with
the measured lines and the CMS plane). **Two reader-reported bugs fixed:** the canvases were
720 px in a half-width card and overflowed (they size to the card now — and `clientWidth` is
undefined in `_test_app.mjs`'s layout-less document, which is why the guard is a guard); and g₄
appeared dead because it scales ONLY m_H, which the parameter card now says and the landscape now
draws. All the new help is in `<details>` blocks.

**PDG masses added to `experiment.mjs`:** m_b = 4.18 GeV and m_c = 1.274 GeV (electroweak review
eqs. 10.15–10.16), m_τ = 1.77693 GeV, m_μ = 0.1056583755 GeV, plus α̂⁻¹(M_Z) = 127.930,
ŝ²_Z = 0.23129, α_s = 0.1187, M_Z = 91.1876.

**The ten GitHub READMEs of the series carry IX-A and IX-B** (`update_series_readmes.py`, applied
and verified: ten rows, one "(this repo)" marker each). Two fixes there: the script could not
carry two records with one part number (the marker keys on the repo now), and its regex demanded
the header line end at "of a series", so IX-B — whose header says "companion to Part IX-A" — was
silently skipped; the suffix is preserved as content.

**THE PAGE EXPLAINS ITSELF, seventh pass — asked for by Carles after using it.** Three pieces, no
new numbers. `src/view/howto.js`: one entry per section (what it answers · what to press · how to
read it, including what makes it not apply), **mounted by the shell** above every section so a new
section cannot ship helpless; `_test_howto.py` gates missing, orphan, thin and self-repeating
entries, each fired against input built to break it. `src/view/demo.js`: a scripted run for
`sun5d`, `spectrum5d`, `dossier`, `bcclass` and `predict` — real edits through the page's own
state, one change per step, caption bar with next/stop, auto-advance, and the reader's model
restored on stop. `src/modules/reading.mjs` + `_test_reading.mjs` (19 checks): the computed object
turned into ordered sentences, each a FUNCTION of the numbers, carrying the hypothesis and the
source, saying what cannot be decided — and forbidden to recommend (the harness fails on
"promising", "viable", "recommend").

**`drive.mjs` earned its keep again**: it walks all 25 sections demanding a how-to with ≥ 2 steps,
then drives the demo, and caught `next` advancing the counter twice — one demo step never ran.

**Two reader-reported defects fixed the same pass**: the canvases sized to 720 px in a half-width
card (they size to the card; `clientWidth` is undefined in the harness's layout-less document, so
the read is guarded), and g₄ looked dead because it scales ONLY m_H.

**Build green across 36 harnesses; drive 131/131; site 28 ok.**

**Next, in the order a GHU researcher would ask for them** (the list handed to Carles this
session): brane matter that pays the ledger, with the boundary-mass matching gate of Part I;
the SM cell at the vacuum (a hypercharge in the span of the vacuum's U(1)s reproducing
Q, u, d, L, e on the massless pieces, with sin²θ_W read off the embedding); a paper-model loader
with anchors (Burdman–Nomura SU(6), Kubo–Lim–Yamashita SU(3), Hosotani–Kobayashi SU(5), HHK's
own SU(5) examples); the sweep filtering on the VACUUM content rather than the symmetric point's;
and the Higgs mass from V'' at the minimum with its normalisation anchored to a published number.

## 2026-09-03 — the panels are joined, and most of what they say is not about the theory

**The bcclass lattice was deployed first**, closing the one gap the 2 September pass left between
the code and the public site (`ghu-explorer f105071`). Then Carles' next agreed thing — *combining
functions into single, more powerful tools* — and it shaped itself, because the probe ran before
the panel this time.

**THE PROBE, WHICH IS THE LESSON OF THE PREVIOUS PASS APPLIED.** Before a line of interface: run
every verdict the instrument can produce about a boundary condition over every member of its
equivalence class, and see what the composition surface actually looks like. Four numbers came back
and they decided everything.

- **The chain is cheap and total**: 2.4 ms per dossier, 400 ms for a whole SU(6) sheet of 84.
- **Two Wilson phases is the ceiling on the vacuum**, and it is not a wall: every boundary
  condition of SU(N) is covered up to N = 5, 95% at N = 6, 87% at N = 7, 62% at N = 10. So
  multi-phase is the ceiling above SU(8), not a prerequisite for the tool.
- **Of eighteen verdicts, seven are about the theory and eleven about the frame.** Constant on the
  class at N = 4…7 and over every class: phase count, #terms in V, depth of the vacuum, whether it
  sits at a symmetric point, N_Δ. Not constant: the apparent unbroken group, where the vacuum sits,
  **Part VII's W**, all three massless counts, the **whole anomaly ledger**, N_v.
- **And invariant is not informative**: `N₀` and `N` take one value over every class at a given N,
  so they separate no theory from any other. Two independent axes, measured separately.

**`One model, every verdict`** is that, as a section — `src/modules/dossier.mjs` +
`dossier_section.js` + `_test_dossier.mjs` (21 checks). The tag is computed on every render, never
read off a list, and the harness hands the same tagger **two decoy lines whose answers are settled
before it runs** — `p`, which the class relation moves, and `p − s`, which it preserves — and
requires the two different tags at three N. Clicking a class-mate keeps the theory and changes the
frame, and the table redraws with the invariant rows standing still: the dynamical rearrangement of
gauge symmetry done to a table rather than described. `drive.mjs` drives exactly that click.

**IT FOUND A FALSE VERDICT ON ITS FIRST RUN, and that is the argument for the whole idea.** *"Is
this model anomaly-free?"* answered **YES for one member of a class and NO for another** — the same
theory — on 4 of the 16 multi-member classes of SU(5) and 5 of the 25 of SU(6). The arithmetic was
never wrong; the word was. With n₊₊ = 0 there is no massless fermion for a bulk fundamental to
leave, so every channel is zero and `clean` came back true about nothing. `an5Ledger` returns a
three-state `verdict` now — *no subject* / *cancels* / *owes* — and the section reads it instead of
keeping its own copy of the condition; the header line beside it had been saying "every channel
cancels" for a model with no fermion in it.

**The same shape, three times in one afternoon, and it generalises: a guard that lives in the
caller is a hypothesis missing from the function.** `sun5dTermTable` refused two phases by name and
was **blind to zero** — no term, no loop, an empty table, a clean pass, and Part VII's five
coordinates and its stability verdict handed to a model with no α to be about. It takes the phase
count now. The dossier's own separation panel warned that its sweep belonged to another N and then
assigned the table over the top of the warning. And `_test_app.mjs`'s id check read `render` and
`init` only, so a section that keeps its DOM in helpers — most of them — was checked against
nothing.

### An outside audit of the deployed source, and five of five were real

Carles pasted a review of the two public repositories the same day. Every finding held up:

- **The permalink carried neither η nor the matter/gauge role**, though both are buttons in the
  calculator and both enter `model()`. A link reproduced a *different model* from the one on screen
  when it was copied. **This is the worst of the five** for a tool whose use is that a claim in a
  letter becomes checkable in thirty seconds.
- **`decodeURIComponent` ran unguarded before `render()`**, so `#x=%` was a blank instrument — the
  2026-08-26 dead-permalink bug through another door.
- **The card export fired two downloads in one tick**, the pattern the `.bib` had already been
  fixed for.
- **The limits block had gone stale** ("Two models, not a framework", "only the result card as
  JSON") — both true when written, neither since the SU(N) builder and the LaTeX export.
- **The site footer said MIT** while both `LICENSE` files say Apache 2.0.

Fixing the first turned up a **second layer under it**: a link carries only what differs from the
default, and *the default is not +1* — the anchor content of a group carries η = −1 and role =
gauge on some slots. Encoding against +1 and resetting to +1 would have lost the anchor's own
values from an untouched model. Both sides call one `anchorEtaRole` now. And the marker is `.em` /
`.ep` rather than `.e-` / `.e+`, because `encodeURIComponent` turns a plus into `%2B` in the
address bar — the same lesson as the pipe that became a comma in the BLKT permalink.

`drive.mjs` gained the checks that were **missing** rather than the ones that were easy: a round
trip through the real buttons with a **control leg that strips the markers and demands the anchor's
own values back**, so the trip cannot pass by never resetting anything; and five deliberately
broken hashes under one rule — *no string a reader can put in the address bar may stop the
interface appearing*. **113 checks, console clean.** `_test_app.mjs` asserts the stale sentences
are **gone**, not merely that some sentences are present.

**Build 1 632 checks green across 29 harnesses; 24 sections; site 28 ok; drive 113/113; zero
console errors at 1440 and at 390.**

**Next, still open and unchanged by this pass**: the SU(N) builder is S¹/Z₂ and its vacuum is one
or two Wilson phases; **brane matter cannot be added** even though the anomaly ledger says brane
fermions pay the bill; **no Yukawas anywhere**; the literature census shortlists papers but cannot
load one and run it; and T²/Z₃ and T²/Z₆ have no class lattice because nobody knows what their
invariants are — which is research, not interface. **And the dossier names a new one that is the
sharpest of them**: every line except the depth and position of the minimum is computed at the
*symmetric point* of the representative, which is exactly why they move across the class. The
massless content **at the minimum** is what would turn the spectrum, the anomaly ledger and the
apparent group into statements about the theory. That is a gap in the tool, not a subtlety of the
physics, and it is written on the page.

## 2026-09-02 — Part IX enters, the panels answer back, and the instrument stops being slow

Part IX went out on 2 September as **two** records — IX-A `10.5281/zenodo.22254861` (the alphabet)
and IX-B `10.5281/zenodo.22254863` (the semigroup) — with two public repositories,
`orbifold-alphabet` and `orbifold-semigroup`. Twenty-one sections became twenty-three.

**Classify an orbifold** (IX-A) takes an integer rotation matrix of rank up to 8 and derives
everything from it: the cone signature, the alphabet by Möbius inversion, the local data, the count
and its degree, over SU(N), SO(N) and Sp(N) side by side. Nothing is entered. A matrix of infinite
order, or one whose characteristic polynomial is not a power of the m-th cyclotomic, comes back
**refused** rather than classified. **Name the relations** (IX-B) is mostly an attribution service
plus a referee for a proposed move, the walk that shows whether a move set actually connects a class,
and the tripod decided — carrying the local/global distinction that gets misquoted.

**Two exponentials in the rank were found and killed.** `frobeniusSchur` walked the whole finite
group per label — `|Λ/D|^r · m`, which is 823 543 elements at rank 6 — and froze the page for 137
seconds on T⁶/Z₇. Character orthogonality collapses the translation sum to one integrality test per
character: 185 ms, 740×. The enumeration budget was counting multisets rather than the datum size and
so bounded nothing; it now divides by the sum of the cone orders.

**The fibre panels became controls.** The plan and the relief share one cursor — a mark in either
stands in the other — and picking a cell answers with what is standing in it: the multiplicity
vectors and their apparent unbroken groups. The relief pick was wrong at first and the round trip
caught it: `pickSurface` prefers the *deepest* mesh vertex within its radius, which on a stepped
relief is the column behind; replaced by projecting each column top, which is cheaper and exact.

**Inline help**: `src/view/help.js`, 50 terms, 68 marks across all 23 sections, one delegated
listener. Where `site/docs.html` already had a definition its wording is reused rather than
rewritten. `_test_help.py` gates the three ways this fails in silence — a misspelt key deletes a
mark, an unreachable entry, a mark outside a template literal shipping as visible text — and carries
its own deliberately-broken input, like `_test_editiongate.py`.

**The narrow layout**: the rail was not hidden below 960px, it was *promoted* — twenty-three section
names before anything a reader came for. It is a drawer now. And `min-width:auto` on grid items
floored every panel at the intrinsic width of its canvas: Hierarchy laid out 785px inside a 390px
phone, twelve of twenty-three sections overflowed. None do. (`.card div:has(>table)` was correct and
cost **forty-five seconds** of style invalidation per class toggle; measured both ways, then
replaced by the pre-`:has()` idiom.)

**Speed, and it was one mistake made twice — recomputing what did not change.** The resolver ran on
every render, including section switches on an identical model; and two sections resolved the whole
module chain *per published row*, every render, for models that are fixed data. One memo now, keyed
on the module set plus the entire serialised model, exposed as `ctx.resolveModel`. Then the
computations themselves: **`VGrid`** evaluates V on a regular grid by splitting the phase with
cos(A+B) and indexing by the integer 2qk (7×, and it *refuses* if a charge is not a half-integer),
and **`FGrid`** evaluates F over a set of alphas with the atom collapse `atlas.mjs` already had, the
sign as a phase shift, and a Chebyshev recurrence (44×). Both are gated pointwise against V and F in
`_test_wilson.mjs` and `_test_hierarchy.mjs`. 818 → 193 ms, 817 → 94, 819 → 70, 586 → 15; nothing
over 300 ms. All 23 sections render identically before and after — text *and* canvas pixel hashes.

**bcclass gained the class lattice.** The only relation preserves `p−s` and `q−r`, the map class →
cell is a bijection (probed: no cell holds two classes), and after the parity turn the lattice is
complete `(N+1)×(N+1)` at every N and both parities. Clicking a cell **loads** that class, so the
members, the groups and the energy follow the pointer. T²/Z₃ is refused, because there a boundary
condition is a 3×3 matrix and this pair is not its class.

**And the census was tried and dropped**, which is the lesson of the pass. `N(A_4, 8D)` is a count on
a 2D integer lattice, so the same panel *should* have fitted; built on that argument it produced an
illegible smear and a forest of spikes, because the congruence leaves one cell in six and each rung
sits on a different residue class mod 3, so the rows are not even aligned. No honest dense picture of
it exists. Removed rather than left as decoration. The four-minute probe that settled `bcclass`
before a line was written is the one that should have run first.

**DEPLOY**: `ghu-explorer` `1a94460` carries everything above except the bcclass lattice, which
landed after it (`ghu-lab df866e1`). `data/series.json` had stopped at Part VIII and the site was
one command away from being published without the paper of the day — `make_series.py`'s own comment
warns about exactly that. It has ten parts now, all fetched.

**Next, agreed with Carles 2026-09-02**: combining functions into single, more powerful tools — his
idea, to be shaped next session. Standing gaps named in the same conversation: the SU(N) builder is
S¹/Z₂ and **one** Wilson phase only (multi-phase is the biggest hole); brane matter cannot be added
even though the anomaly ledger says brane fermions pay the bill; no Yukawas anywhere; the literature
census shortlists papers but cannot load one and run it; and T²/Z₃ and T²/Z₆ have no class lattice
because nobody knows what their invariants are — which is research, not interface.

## 2026-08-29 — Part VIII enters: the map backwards, the clusters, and the census

Part VIII was published on 29 August (concept `10.5281/zenodo.22159036`) and the instrument had
none of it. Two sections now, both `Part VIII`, sitting next to Hierarchy because they are the same
map: **Design a scale** and **Count a rung**. `build/make_data_viii.py` reads the three archived
runs — `inverse_design.json`, `reachable_set.json`, `rung_census.json` — and injects the `inverse`
and `census` blocks into `data/su7_km25.json`, refusing to run if any of the three archives a run
whose own controls went red, or if its lattice disagrees with the one the page derives.

### What the page computes and what it reads

| computed here | read from the archive |
|---|---|
| the decision at a rung: the five certificates, the finite enumeration, the exact-potential verification of every design | the cluster ends — finding the floor of rung 1 means enumerating 423 631 contents and minimising the exact potential on the survivors |
| the **point set** of rungs 1 and 3 (423 631 and 3 888 823 contents, 0.2 s and 1.7 s) | the ends of rungs 5 and 7, which are 15.8 M and 48.9 M contents and past any browser |
| the whole census N(A₄, 8D), by dynamic programme, in ~20 ms | nothing — the archive is only what `_test_census.mjs` holds it to |

### Four things this pass found, and each is now guarded

- **A cluster is not an interval, and the first drawing said it was.** A content fixes
  (A₄, 8D, G) and the two identities then fix ONE pair (1/R₅, m_h), so a rung's image is a FINITE
  SET. `rungPoints` enumerates it: rung one is **35 points**, 31.46 GeV apart on average, widest
  interior gap **59.44**; rung three is **65**, widest **30.83**. Those are the paper's own
  numbers, recomputed, and with them the page derives the **45×** the certified gap is measured
  against instead of quoting it. Drawn as a comb over the bar, so both facts stay visible.
- **A capped sweep reported a short answer as a complete one.** The default cap was 1.5 M and
  rung three is 3.9 M, so the panel printed *54 points* instead of 65 and said nothing about the
  cut. The cap is now derived from the same threshold that decided to attempt the rung, and
  `_test_inverse.mjs` runs a deliberately capped sweep and asserts it reports itself capped.
  [[a-guard-in-the-script-is-a-missing-hypothesis]]
- **The fibre panel picked the class by SIZE and got the wrong one.** At (A₄, 8D) = (86, 1) there
  are two classes with a single 2W: one of 86 contents and one of 81. The paper's is the 81 — the
  one at the **measured Higgs mass**. A class is one potential, so it has one α, one m_h and one
  scale; the panel now selects by that scale and shows it in the table, and the harness asserts
  that selecting by size would have got it wrong. [[a-control-that-cannot-fail]]
- **`_content()` in the generator read parities off fixed character positions.** `"7(+,+)"[2]` is
  a sign and `"28(+,+)"[2]` is a bracket, so every two-digit representation came out of the
  archive with parities (−1, −1) — and the only symptom was that a witness loaded from the archive
  was a different content from the one archived. Parsed with a regex now, and the harness that
  caught it re-derives every archived witness through the closed form.

### Traps that cost time and are worth knowing

- `gaugeSeed(model, data)` returns `{name, gauge, seed}` and not the term table. Two sections
  passed the whole object to `moments`, which then said `terms is not iterable` — from inside the
  BUILT page, so the trace pointed at a line number in the bundle. `TRACE=1 node _test_app.mjs`
  prints the stack.
- `_test_app.mjs` evaluates the engine out of `app/index.html`, so a fix to `src/` that has not
  been rebuilt is invisible to it. Rebuild before believing a failure.
- JS `%` keeps the sign of the dividend and every rung below the gauge seed has a negative one, so
  the mod-6 law is written the arithmetic way (`((x % 6) + 6) % 6`). The candidate seed has
  `2A₄ = −27`, and `-27 % 2 === -1` in JS: a harness comparing it to `1` failed on a true fact.

### The section that had two branches and would have been photographed in neither

The designer opens on *nothing asked*, which says least of the three states it has. `shoot.mjs`
gains an `inverse` variant list: resolve the clusters, ask inside the gap (7.5 TeV → the roster,
closed by `floor` alone), then ask for 9.0 TeV (→ a content, verified on the exact potential), so
the main frame lands on a design. `#cnGo` joins the on-demand button list.

## 2026-08-29 (second pass) — a builder for ANY 5D SU(N), and the shell learns to say so

Carles asked for the lab to become the tool GHU research needs rather than the tool our papers
need. The literature says what that is: every model in this corner is built on the one-loop
Wilson-line potential for a given orbifold boundary condition, and the general formula for 5D SU(N)
on S¹/Z₂ is Haba–Yamashita, *JHEP* **05** (2004) 059, §5 — the same paper whose SU(3) special case
the `fived` section already stood on. `src/modules/sun5d.mjs` is that formula; `SU(N) builder` is
the section. **The model is the input**: four block sizes and a bulk content, and out come the
unbroken subgroup, the number of Wilson-line phases, the potential written term by term, and its
minimum — for a group no data file in this repository has ever heard of.

**The bridge is the point.** A term here is `{m, v, d}` — a coefficient, an integer vector over the
phases, a shift — and with ONE phase that is exactly the kernel's `(m, s, c)`, because
cos(nπ(cα − 1)) = (−1)ⁿcos(nπcα). So `sun5dTermTable` hands any one-phase SU(N) model to `moments`,
`alphaMin`, `coordinates`, `stabilityW` and `F`, and with them to Part VII's closed form, its five
complete invariants and its stability criterion. The panel prints which of those travel (theorems
about the shape) and which do not (theorems about the SU(7) lattice, which become measurements you
can check — and which fail for SU(6), as it says).

**RETRACTADO 2026-08-30 — aquí decía que a su fórmula le faltaba el valor absoluto.** Sus (5.9),
(5.10) y (5.17)–(5.20) imprimen `|n₊₊ − n₋₋|` y `|n₊₋ − n₋₊|` **con barras**, las seis, en la página.
Nada faltaba. Las barras van en **CMEX10** y en ese PDF mapean a **U+000C**: toda extracción de
texto las tira en silencio, `pdftotext` y **también PyMuPDF**, en todos sus modos. Un delimitador
perdido no deja restos — la fórmula mutilada sigue leyéndose bien — así que no hay error que notar.
El módulo **siempre** usó el valor absoluto, que es lo que dicen ellos, de modo que **ningún número
del instrumento cambia**; lo que cambia es una frase nuestra sobre su artículo. La retirada está en
`changes/2026-08-30-the-absolute-value-was-already-there.md` y en la cabecera de `sun5d.mjs`.

`_test_sun5d.mjs` sigue comprobando los cuatro ejemplos verbatim (44 checks), la invariancia
`A → PAP†` bajo `(P,P′) → (−P,−P′)`, y que la lectura **sin barras** FALLA — ahora como guardia
contra el fallo de extracción, que es exactamente la fórmula equivocada que una herramienta te da.
La herramienta que lo caza es `Curiosity/research/smeft_formalization/pdf_glyph_audit.py`.

**Two overclaims of ours, caught by looking at the shot.** The vacuum panel announced "the Hosotani
mechanism" for a minimum at a = 1 — which is the OTHER SYMMETRIC POINT, not a broken vacuum: V has
period 2 and is even, so [0,1] is a fundamental domain and its ends are the pair Part VII's
criterion compares. Three verdicts now, with W by name. And the paper's ½ (V = (C/2)Σ…) makes
`F1minusF0` exactly twice the difference this module reports; the factor is stated in the panel and
asserted in the harness.

**The shell gained one thing.** A section may declare `holds(ctx)` and the header shows that line
instead of the shell model's — because this section may be holding an SU(6) while the shell carries
an SU(3), and the header is the one element a reader trusts without looking. `_test_app.mjs`'s
invariant became: every built section brings markup, and modules **unless** it declares `holds()`.
`build_site.py` and `_test_site.py` learned `part: instrument` for a change entry that belongs to
no paper.

**Build after both passes: 1 290 checks, 20 harnesses, 15 sections, 0 console errors, drive 18/18,
site 28 ok and 0 overflow.**

## 2026-08-29 (fifth pass) — the anomaly ledger: what that content OWES

`src/modules/anomaly5d.mjs` + the section `Anomalies`, sharing the builder's model like the
spectrum panel. One model, three views: the potential and its vacuum, what the model contains, and
the bill that content runs up. Every channel of the unbroken group — [SU(n)]³, U(1)×[SU(n)]²,
U(1)³, U(1)×[grav]² — with an **exact rational** coefficient, using the kernel's own
`charges.mjs` arithmetic (Part VI's), because the collision guard refused a second `gcd` and was
right to.

**Why the 4D anomaly is the right object**: Arkani-Hamed–Cohen–Georgi hep-th/0103135 eq. (4.38),
`∂_C J^C = ½[δ(x₄) + δ(x₄ − L)] Q` — it lives on the fixed points, does not depend on the shape of
the mode, and "the cancellation of the four-dimensional anomaly is **sufficient** to eliminate the
five-dimensional anomaly". Quoted on the page. **And a non-zero row is not a verdict**: brane
fermions conjugate to the unwanted zero modes contribute to the same channels with the opposite
sign, which is Part VI's reading generalised off its one model.

**THREE PREMISES OF MINE WERE WRONG PHYSICS, and the harness caught all three:**
- *p = s makes a spectrum vector-like* — no. The left-handed piece is in the (+,+) block and the
  right-handed one in (−,−), and those are **different SU factors** even at the same size.
- *Flipping ηη′ conjugates the content* — no. It moves the zero modes to the OTHER pair of blocks;
  with q = r = 0 one sign gives zero modes and the other gives none at all.
- *An unbroken boundary condition is vector-like* — no, it is the **maximally chiral** case, one
  zero mode per bulk Dirac fermion. It is ACG's own setup and it is anomalous.

What replaced them is stronger: **an adjoint bulk fermion must be anomaly-free on every boundary
condition**, because the adjoint is real — and the module FAILED that at first, counting the
off-diagonal (a,b) and (b,a) as two fundamentals when the second is an ANTI-fundamental. Plus a
piece fed in with its own conjugate, which tests every sign at once.

Two smaller ones, each a class: `an5U1` wrote n_a where n_c belonged and produced generators that
were not traceless (caught by the first check, and it would have poisoned every U(1) channel
silently); and a U(1) is listed only when its generator is not the zero matrix — with one block
filled there is no U(1), and printing rows of zeros for it reads as a cancellation that is not one.

**Scope, on the page**: 5D SU(N) on S¹/Z₂. Where the anomaly SITS between the two fixed points is
not decided here — ACG's even split is for the case they treat, and a broken group can put
individually non-zero localised anomalies with a vanishing sum, for a Chern–Simons term or brane
fields to absorb. And **not 6D**, so it is not about Komori–Maru.

**Build: 1 449 checks, 24 harnesses, 19 sections.**

## 2026-08-29 (fourth pass) — the 4D spectrum: what the model CONTAINS

The keystone of the three: the builder gives the dynamics, the classes say which models are the
same, and neither says what a model **has**. `src/modules/spectrum5d.mjs` + the section
`4D spectrum`, which **shares the builder's state** — one model, two views.

One rule, Haba–Yamashita eq. (3.5): the mode expansion is fixed by the pair of Z₂ parities, and only
(+,+) has a zero mode. **A_y carries the opposite parity to A_μ**, so the massless scalars sit
exactly where the vectors do not; **a Dirac fermion's chiralities carry opposite parities**, so a
massless 4D fermion is automatically chiral.

**FAMILIES, NOT A TOWER, and the reason is a trap.** The sources publish the spectrum as a multiset
of families — multiplicity, KK offset, charge — and this reports exactly that. Turning families
into levels needs the cos/sin bookkeeping at n = 0, which is precisely where the two integer
families differ: (+,+) expands in cos and HAS a zero mode, (−,−) expands in sin and has none. A
tower drawn by evaluating a family at n = 0 puts states at zero mass that are not there. So the
massless content comes from the PARITY rule and the panel says what it does not do.

`_test_spectrum5d.mjs`, 37 checks: HY (3.9), (3.12), (3.16), (3.18), (4.28), (4.32), (4.34) as
whole multisets — each transcription is verified to be the WHOLE list by adding to the dimension of
the representation, so nothing can be dropped unnoticed — plus HHK (3.20) derived on five boundary
conditions, plus the chirality statement with its vector-like negative.

**And the control that pays for both modules: the spectrum and the potential are the same data.** A
cosine `m·cos(nπ(c·θ − d))` is two states at charge ±c/2 with d = 1 the half-integer tower, so
Σ cos(2πnQ) over the states must be the potential's bracket — exactly twice it, since the potential
counts each ± pair once. 96 cases at 5e-15, and again on every render of the page.

**Three things the first version got wrong, each fixed and each a class:**
- `sp5States` did not remove the adjoint's trace, so the zero-mode count came out one too high.
  The trace is a definite state — charge 0, bare parity (η, η′), which for A_y is (−η, −η′) — so it
  is removed in ONE place and every count downstream is right without remembering to subtract.
- I read the paper's "11 × n²" as HHK's N(++). It is not: **the families and the parity sectors are
  different partitions of the same states**, and they differ here by the two (+,+) states the
  Wilson line carries off zero charge. Both are now asserted, side by side.
- The panel labelled θ = 1 "the vacuum". It is the OTHER SYMMETRIC POINT, and the panel now names
  the gauge-equivalent boundary condition it belongs to — one class move away. Same overclaim the
  builder's own verdict was corrected for, made twice in two days.

Also: `SU(1)` is not a group, so a size-one block prints "singlet"; and A_μ and A_y share a family
list **on purpose** — the offset depends on the product P₀P₁ and A_y flips both parities — which
the panel now explains rather than leaving to look like a repetition.

**Build: 1 384 checks, 22 harnesses, 17 sections.**

## 2026-08-29 (third pass) — which boundary conditions are the same theory

The other computation the whole field redoes by hand, and it was the "next" of the pass above.
`src/modules/bcclass.mjs` + the section `Boundary conditions`, in a family of its own because it
is about neither a model nor a dimension.

**S¹/Z₂**: a BC is [p, q, r, s] — the SAME four block sizes `sun5d.mjs` takes, HHK eq. (2.10) being
Haba–Yamashita eq. (5.1) — and the one relation is [p,q,r,s] ~ [p−1,q+1,r+1,s−1] (HHK *PTP* 111
(2004) 265 eq. (2.21); Takeuchi–Inagaki *PTEP* 2024 033B03 eq. (35), re-derived from trace
conservation alone). **T²/Z₃**: a BC is a 3×3 multiplicity matrix and the relations are TI eq. (46).

**Everything is orbits, walked.** HHK's n₁ = C(N+3,3), n₂ = (N−1)N(N+1)/6 and **(N+1)²** come out
of the orbit structure for every N to 14 — their theorem as a measurement. The class invariant is
the pair of eigenvalue spectra (the conserved traces), and its **completeness is measured, not
assumed**: complete on S¹/Z₂, and NOT on T²/Z₃, where the moves are 3-cycles rather than the 2×2
swaps that would connect every matrix with the same margins (477 classes among 495 BCs at N = 4).
Inheriting the 1-D answer would have been the easy mistake.

**The energetics, with the comparison it refuses.** HHK §3 eq. (3.25): N₀ (BC-independent), N_Δ
(divergent λ_Δ, but constant on a class — checked on every class of every N tried) and N_v (finite).
So members of a class can be ranked and classes cannot, and the panel says so. Eq. (3.27) is
reproduced term by term as a polynomial in (N_h, N_f5, N_f10) at 36 sampled points, and with it
HHK's conclusion that SU(5)'s [2,0,0,3] is preferred when N_f5 = N_f10 = 0. **The sign of v(½) is
taken from that conclusion**, not from my reading of a formula the text layer garbled — and the
harness pins both halves.

**A real defect in this repo's build, latent since the first commit.** `build_app.py` ran its
harnesses with `text=True`, which decodes with the machine's ANSI codepage. On Windows that is
cp1252, which has five UNMAPPED bytes (0x81, 0x8D, 0x8F, 0x90, 0x9D); a harness printing an omega
killed subprocess's reader thread and `stdout` came back **None with returncode 0**. It was only
noticed because the next line called `.strip()` on it — one line later and a RED harness could have
been reported green. Now `encoding="utf-8", errors="replace"`, and an empty capture is a fatal.
It also explains the mojibake this build printed for months.

**Build: 1 347 checks, 21 harnesses, 16 sections.**

**Still open, from the same sweep:** T²/Z₂ (three basic operators, not two), and T²/Z₄ and T²/Z₆,
where the trace conservation can change eigenvalue degeneracies and off-diagonal classes exist —
the open ends Takeuchi–Inagaki name, and now this panel's too.

## 2026-08-29 — Part VIII enters: the map backwards, the clusters, and the census (first pass)

**Build: 1 244 checks, 19 harnesses, 14 sections, 0 console errors, drive 18/18.**

> State at 2026-08-26. The section below is from that pass; the 2026-08-09 handoff follows it
> unchanged and is still the map of the code.

## 2026-08-26 — the instrument stands on the PUBLISHED Part VII, and the site is current

The five sections were closed on the 9 August draft of Part VII. The paper deposited on 24 August
(concept `10.5281/zenodo.22087251`) keeps the draft's 10.03 TeV as the relaxation's bound and adds
three levels under it, and the instrument now carries all of it — **read from the archived runs
in `Curiosity/research/smeft_formalization/part_vii/outputs/`, never typed** (`build/make_data.py`
refuses to run without them):

| level | 1/R₅ | at | bounds |
|---|---|---|---|
| relaxation | 10.03 TeV | (215, 1) | any content — the LP dual; its own vertex is **empty** |
| attained | 10.01 TeV | (212, 1) | any content whose EW point is stationary; the witness is a **false vacuum** |
| **true vacuum** | **9.22 TeV** | (104, 1) | any content whose EW point is its vacuum — the physical one; witness exact 9157 GeV |
| at m_h = 125.2 | 9.09 TeV | (101, 1) | the benchmark at the measured mass |

What the kernel gained: `stabilityW` (W = Σ_{c odd} m(−s), F(1)−F(0) = 31/16 ζ(5) W, [8]'s
criterion), `coordinates` (the five complete invariants (A₄, 8D, 2U, V, 2W), Theorem 3),
`surfaceInvR5` (identity (II), the function every level is a value of), and `gaugeSeed`: the
gauge sector is a **convention of the model** (`conventions.gauge_seed`, default `published`),
and the data file carries the candidate parity-resolved split of §13 under which 8D is even, A₄
half-integral, the relaxation ceiling is 7.38 TeV at 8D = 2, and Theorem 1's hypothesis is not
met — Theorem 2 and 2W-odd survive, the base point moves by (9, 9, 9, 0, 0). The hierarchy
section has the switch, the laws table says which law depends on it, and a panel reports the
other symmetric point with a false-vacuum verdict; the anomalies section's ladder note follows
the seed. `_test_hierarchy.mjs` grew from 66 to 166 checks, all against archived numbers
(W on the five rows, both witnesses, every generator's five coordinates, the four congruences of
eq. (64), the seed shift). Build: **514 checks green**, 0 console errors, drive.mjs 18/18.

**Three things only this pass found, each now guarded:**

- **Every permalink was dead on arrival.** `app.js` ended `if (!decode()) render();` — a page
  opened with a hash decoded it and rendered nothing. Found the first time a harness opened a
  deep link (to photograph the seed switch). `_test_app.mjs` now asserts decode-then-render.
- **`--legacy` must point at `ghu-explorer/tools-2026-07`, not the root**: since the 9 August
  deploy the root serves the home page. Pointed at the root, the "carried" July pages are the
  home page and the link check fires. Documented in `build_site.py`'s docstring.
- **The site gate stopped dead once every part was published.** Two breakers looked for an
  undeposited part to break; with none, `StopIteration` and SITE RED for lack of something to
  break. `_undeposit()` now withdraws a record in the broken copy instead. [[a-test-that-measures-progress]]

Also: `data/series.json` refetched — VI and VII published, repos linked; the Part IV entry of
2026-08-11 (arXiv:2608.09619) that had been written straight into ghu-explorer's HTML is now a
`changes/*.md` here; a 2026-08-26 note logs this update against Part VII; the ghu-explorer README
names VI and VII with their DOIs. Deployed to `karlesmarin/ghu-explorer`.

**Next (lote B, agreed with Carles 2026-08-26, in this order, same structure — module + section
+ harness, 3-D where it helps):** (1) Part VI's six anomaly channels + the rung ladder
`extra(L) = (1−k)/2` + the 14 → 2 assignments + the `q_φ = |A_j|/n` rule, which closes the one
`unknown` the anomalies section declares about itself; (2) "same potential?" on the five
coordinates, with the kernel (42) and the canonical basis (43); (3) screening a published table —
the invariant `K = m_h α_min/√F'' = 2.2456 g₄`, the laws, and the comb `ΔM² = 8π²m_W²/(ζ(3)·8D)`;
(4) Part II's gate `(a+2b+3c) odd ∧ b ≥ 1 ∧ a+b+c ≥ 3` in the selection section. Then, for
researchers outside this series: the general 5D SU(N) on S¹/Z₂ potential (Haba–Yamashita, which
§11 already reproduces) and a zero-mode spectrum by parities.

### Lote B, tool 6 — DONE 2026-08-27: "Multiplets & parities", and the layer under the term tables

The last item of lote B and the day's new finding turned out to be **the same object**, so they
shipped together. Everywhere else a representation IS its term table — an aggregate, transcribed
from eqs. (73)–(76). Underneath sits the decomposition into multiplets of SU(3)_C×SU(2)_L, each with
three Z₂ parities, and from that one layer three things fall out at once:

- **the term tables stop being quoted.** `build/make_data_multiplets.py` encodes eqs. (41), (57),
  (69), (70), derives all nine tables (four reps × two parities, plus the gauge sector from eq. (68))
  and **refuses to write the `multiplets` block if any disagrees**. All nine match. So does the hand
  count of doublets, 1, 5, 10, 16 — a third, independent number.
- **the zero-mode spectrum**, which is what a reader outside the series needs. And it needs no
  second rule: `s = η·η′·P₅·P′₅` is *both* the sign of the winding sum (eq. 72) *and* the zero-mode
  test — by eqs. (39)–(40) a zero mode exists iff `ηP₅` and `η′P′₅` agree, i.e. iff `s = +1`, and it
  is left-handed when both are +1. One sign, two consequences.
- **the P₆ split, and the cancellation**: one `48(+,+)` cancels the gauge sector identically across
  all three channels of the periodic sector, and the whole residue (4.5 in the app's convention,
  9 in theirs) sits in the antiperiodic one. It bears on the open question about that sector's
  degree-of-freedom count: the cancellation holds under eq. (68) as printed and is destroyed by the
  Faddeev–Popov-subtracted variant, which is a consistency argument for the published count.

`src/kernel/multiplets.mjs` + `src/modules/spectrum.mjs` (the module answers for the content
actually loaded; the section's controls are exploration on top) + `src/sections/multiplets_section.js`.
`_test_multiplets.mjs`: **178 checks**, including the two that could have killed the finding — a
`48(+,−)` must NOT cancel, and neither must the Faddeev–Popov variant of the gauge count. Both hold.
Build green, 12 sections, `drive.mjs` 18/18, console clean.

**Three traps, all caught by a control rather than by reading:**

1. **The shell calls `sec.init(ctx)`, never `sec.mount(ctx)`.** The first version defined `mount`,
   copied from `escape_section.js`, which happens to have both. The section built, rendered, passed
   every harness — and shipped with two empty rows where the representation and parity buttons
   should be. **Only the screenshot showed it.** Every other section uses `init`; this was the only
   `mount` in the tree.
2. **`class="pill"` does not exist.** The house button is `button.st` with `.on` for selected, and
   for text wider than a glyph it needs `style="width:auto;padding:0 9px"`.
3. **Six generic top-level constants are six collisions waiting.** `LABEL, P6, P5, P5P, COLOUR, DIM`
   collided with names already in the single inlined scope — `channels` was caught by the build's
   collision guard, `P5` only by `tests/run.mjs`. They are now one frozen object, `MUF`, and
   destructuring it at the top of a module would recreate exactly the problem.


### Lote B, tool 1 — where it stands at the close of 2026-08-26

**Done and green (618 checks):** `src/kernel/charges.mjs` — exact rationals and the whole of
Part VI's charge arithmetic (the six channels state by state, `channelPolynomial` by exact
interpolation, the ladder `extra(L) = (1−k)/2`, `hosts(k)` from their eqs. (37)–(40), the
`assignments()` enumeration that returns the 14 and the 2, `protection()` = Prop. 3 with the
brute-scan control, `residual()` and the gcd table, the identity U(1)′ = T3L + Y − (B−L)).
`src/modules/escape.mjs` reads the BRANE half of the record — `model.brane = [{kind:"quarks",
X_Q}, {kind:"leptons", rungs:[k…]}, {kind:"scalar", q_phi}]`, defaults echoed — and provides
`brane, channels, ladder, assignments, protection, residual, bill_escape`. `_test_escape.mjs`
holds all of it to the archived table (`data.escape_assignments`, read by `make_data.py` from
`part_vi/outputs/su7_realisable.txt`) and to the paper's numbers: 90 checks. The module is
mounted in the **anomalies section**, whose six-channel card now computes instead of saying
"not computed here" — the `unknown` set shrank by one, and `_test_hierarchy.mjs` names the
new set.

**DONE 2026-08-26 (second pass) — the section stands and the site carries it:**
1. `src/sections/escape_section.js` built as specified: the brane card (N = 1–3 generations with
   a rung each, X_Q typed or forced with the forced value echoed, q_φ from the three supplies or
   typed), the six channels with polynomial and roots, the ladder with hosts and parities, the
   twenty assignments (click to load), the selection rule + residual in one card, the bill against
   the model's own 8D, and **the rung cube in 3-D** — 64 ordered triples under `surfaceView` /
   `surfaceProjector` with the house mouse contract (drag turns, wheel raises), the
   family-universal diagonal dashed through it. `app.js` gained `state.brane[group]`,
   `ctx.setBrane()` (one `cleanBrane` sanitiser shared by the typed fields and the permalink) and
   `su7_km25.brane=x:…|r:…|q:…` in the fragment, exactly as the seed was done. Build **623
   checks green** (app 94, escape 91), drive 18/18, shooter 0 console errors, site 26 ok +
   broken-on-purpose, site shooter 15 × 2 widths, 0 overflow.
2. `build_site.py` `SECTION_NAMES` + `make_series.py` Part VI `["anomalies","escape"]` done;
   home page says six computations; ghu-explorer README says six sections and describes the cube.
3. **Two things only this pass could find:**
   - **The blue class of the cube is EMPTY** — the spec above guessed "blue = protects but a
     channel survives", and the enumeration says no such multiset exists: every one of the 20
     that protects also cancels all six channels with ≤ 3 singlet neutrinos. Protection never
     costs an anomaly. The legend says "empty", the note states it as a computed fact, and
     `_test_escape.mjs` pins the four class counts (6 / 0 / 12 / 2). [[the-absolving-half-of-a-gate-is-never-tested]]
   - **`dressable` is a list, and an empty list is truthy**: the supply table showed FAILS on all
     three q_φ while the verdict box above it said "protects" — shipped in the first build, caught
     by photographing the deep link, fixed to `dressable.length`. The absolving half of that
     table had never rendered until a permalink with rungs (0,0,1) was opened.

**Lote B, tool 2 — DONE 2026-08-26 (third pass): "Same potential?" · Part VII.**
`src/kernel/canonical.mjs` (the per-multiplet coordinate vectors computed from the term tables;
the kernel relations of eq. (42) SOLVED by integer Cramer and verified on all five coordinates,
never quoted; the canonical map of eq. (43); `latticeIndex` = |det| of the five canonical
generators) + `src/modules/samepot.mjs` (the model's canonical representative in the result card)
+ `src/sections/samepot_section.js`. Content A is the shell's model; content B is view state — a
probe, in no permalink and no card. The section OPENS on the theorem working: B = canonical of A,
a different multiset with the same five, the dashed curve riding on the solid one, max |F_A−F_B|
~ 3e-11 printed as the control. The kernel relations are →/← buttons that rewrite B without
moving Δ. `_test_samepot.mjs`: 46 checks against lattice_lift.py's archived matrix, the printed
coefficients (20,17 / 24,18 / 1,4,1), the exact potential per relation, the archived probes, and
index 373 248 = 2·72·2592. Build **669 checks green**, 7 of 7 sections, 0 console errors.
`shoot.mjs` gained a samepot VARIANT that loads row (5) into the probe and shoots the NEGATIVE
branch — the escape section's dressable bug taught that the absolving half must be photographed —
then restores (a variant whose `set` returns false mutates without shooting). Registered:
`SECTION_NAMES`, Part VII `["hierarchy","samepot"]`, home "seven computations", README seven.

**Lote B, tool 3 — DONE 2026-08-26 (fourth pass): "Screen a table" · Parts VI–VII.**
`src/kernel/screens.mjs` (exact term-wise derivatives of F — the same series su7_anchor_mh.py
sums; `screenLaws` on (k, 2A₄) so the candidate seed's half-integral A₄ stays an integer;
`screenK`; the comb of eqs. (46)–(47): `combMu/combM2/combA4/combSpacingM2/combMatch`) +
`src/modules/screen.mjs` (the archived K table in the card) + `src/sections/screen_section.js`.
`make_data.py` reads `part_vi/paper_data/su7_anchor_mh.json` → `data.screen` (NaN → null: Python
writes NaN, browsers refuse it). The section screens a FOREIGN row (view state): the mod-6 law on
two integers, K with F″ typed or computed from the model at their α, and the comb in a WINDOW
with every rung cut at its own certified ceiling — the five published rows ship pre-screened
(g₄ ≈ 0.60/0.62/—/1.87/0.60; row (3) not at a minimum). `_test_screen.mjs`: 37 checks against
the archive to 1e-9, the paper's printed 0.42/0.039 TeV² and 21 GeV, and identity (II) on all
fifteen per-rung levels. Build **705 checks green**, 8 of 8 sections, 0 console errors.
**The trap this pass found and closed:** with an honest tolerance the high rungs' teeth are
denser than the tolerance, so counting teeth past the rungs' ceilings EVERY mass "lands on a
tooth" — the screen-hit photograph showed "33 teeth" where the true count of reachable ones was
1. The ceilings' monotonicity (now a harness check) bounds the uncertified rungs, hits split
into reachable/ghost, and the verdict says why counting ghosts would screen nothing.
[[a-test-that-admits-the-trivial-element]]

**Lote B, tool 4 — DONE 2026-08-26 (fifth pass): Part II's three gates, in the Selection section.**
`selection.mjs` gained `dimSU4`, `cellGates` (the conjunction `hostsGeneration` already there,
said in three NAMED clauses: centre/middle/size, with N, dim, extent 12b) and `minimalAdmitting`
(brute force over labels ≤ 8, so Part I's headline — the 60 is minimal — is RECOVERED, not
quoted). The section gained the probe card (steppers, opens on (0,2,1); both branches
photographed via a shoot VARIANT) and the catalogue's generation column now names WHICH gate
refuses each rep. Cross-paper fact stated and pinned: an admitting rep always has odd centre
charge, so it always forces the FULL torus — Parts II and III read one bit in opposite
directions. `_test_selection.mjs` 41 → 53 checks (dimSU4 against all 119 archived catalogue
dims; (0,2,1)/(1,2,0) at dim 60 and nothing smaller; N integer and ≥ 3 on every admitting
triple; the 15 = (1,0,1) refused by ALL THREE gates — a hand-count in the first draft said two).
`make_series.py`: Part II → `["selection"]`, so its paper page now points at the instrument.
Build **716 checks green**, still 8 sections, drive 18/18, 0 console errors.

**Tool 5 — DONE 2026-08-26 (sixth pass): "Five dimensions" · a THIRD group, the first for
readers outside the series.** Haba–Yamashita's 5D SU(3) on S¹/Z₂ (JHEP 02 (2004) 059), whose own
summary calls analysing the vacuum structure the hard part and whose paper never locates a
minimum. `build/make_data_hy.py` → `data/su3_hy.json`: the coefficient table of their eq. (3.20)
EXTRACTED from `part_vii/hy_predictions.py` by evaluating its own `hy_table()` on unit contents
(never transcribed), the 60-row archived prediction bank verbatim, the census (1 277 vacua), and
the anchor = the smallest bank row. `src/modules/fived.mjs` (counts → four-row table → moments →
closed-form α_min with a numeric control run on every render; the blind direction recomputed
live; `spectrum5d` — tower offsets φ = (cα−δ)/2 read back from the table's own phases) +
`src/sections/fived_section.js` (six steppers; three one-press facts: pure gauge D = −9, the
marginal trio 8D = 0, the blind step; the potential with its located vacuum; the KK level
diagram). `_test_fived.mjs`: 19 checks — the bank re-derived to 2.7e-14, the §11 printed numbers
(A₂=3, B₂=4, 8D=0), 8D even on 729 contents, the unknown for an uncovered rep. Build **738
checks green**, 9 sections, 3 models, drive 18/18, 0 console errors. Scope stated, not fudged:
the SU(3) case their (3.20) covers; the general-N sweep of §11 is CITED (no archived general-N
run exists to stand a kernel on).

**Tool 6 — DONE 2026-08-26 (seventh pass): "Collider" · Part VII §10, the showcase.** Carles
asked for spectacular-but-effective, parameterisable, visual. What it is: `src/modules/collider.mjs`
(the one-loop αs runner exactly as `collider_dictionary.py` runs it; `coloronOf` — M₁ = 1/R₅,
√2·g_s, Γ/M = 2αs; `lambda8Of`; `formFactorSpace/Time` — πa·coth(πa) / πb·cot(πb); `chiRatio` =
F(t)² at |t| = M²jj/(1+χ)) + `src/sections/collider_section.js`, LIVE on the model's own 1/R₅
**with a typed 1/R₅ override** (a probe, labelled as such, working even when the model has no
vacuum — a reader with no stake in this series can ask for the curves at THEIR mass). Panels:
the dictionary + the four archived branch rows · "Where the CERN programme meets this" (the
quoted teeth verdict — Δχ² 12.0 vs 3.84, next 244, escape beyond a thousand, sign flip at half
quantum — plus HL-LHC/FCC-hh reach, cited not computed) · the ONE-function plot (contact
expansion, spacelike coth, timelike cot with the poles AS the resonances) · **the distortion as
a house relief over (M_jj, χ)** — the measurement's own binning — drag/turn/wheel with a typed
(M_jj, χ) probe · **the ratio table at the recast's own bins** (kk_dijet_lo.py's grid, read not
typed), the numbers a fit would want. `make_data.py` reads `collider_dictionary.txt`,
`kk_resummation.json`, `kk_dijet_lo.json`, and QUOTES the eq.-(46) teeth from the published tex
(the profiling recipe is `make_fig_chi2.py`'s; a near-miss re-derivation was measured — 11.1/13.3
vs the printed 12.0 — and NOT shipped). `_test_collider.mjs`: 22 checks — the four branch rows,
Λ₈ 7.79/18.48, the archived EFT coefficient and width-shift giveaway, all 10 archived closed-form
ratios to 1e-9, pole/expansion identities, the resolver wiring. One Greek-uppercase trap paid
again: χ in a `<th>` became Latin X (class `.lc`). Build **782 checks green**, 10 sections,
drive 18/18, 0 console errors. shoot variant: the probe typed at 3.97 TeV.

**Tool 7 — DONE 2026-08-26 (eighth pass): the sixth row, pre-registered, in the hierarchy
section.** `make_data.py` reads `part_vi/paper_data/su7_sixth_row.json`. The card states the
confound (n(48) and the published α perfectly rank-correlated across their five rows, so the
1.94/1.20 anchor ratio cannot name the locus), lists the two publishable candidates that break
the lock — click to load, loaded one highlighted — each with BOTH committed predictions
(0.0378/0.0612 and 0.0240/0.0148, factor 1.62), fixed in print before any such row exists.
**The lesson this pass paid for:** the archived α are minima of the EXACT potential; the
resolver's headline is the closed form, 0.4 % away. The first harness draft compared them raw
and failed; the fix compares each with its own kind (numericMin + exact dF against the archive
at 1e-3) and pins the closed form to the archive BY ITS OWN ERROR LAW (≤ 0.71 %), with the card
saying so — a property, not a discrepancy. [[compare-regions-from-the-same-evaluations]]
`_test_hierarchy.mjs` 166 → 180 (including the confound itself checked on their five rows).
Build **796 checks green**, 10 sections, drive 18/18, site clean. NOTE: the Pages build for
`62295a9` (tool 6) sat in "building" for 30+ minutes; the tool-7 push supersedes it — if Pages
sticks again, check `gh api repos/karlesmarin/ghu-explorer/pages/builds/latest`.

**Tool 8 — DONE 2026-08-26 (ninth pass): the wedge, in the anomalies section.** The donation
headline held to a harder standard: over the whole (w28, w84) family of repairs, "row (2) is the
unique row" survives on a REGION — drawn cell by cell, so the shading IS the two inequalities
evaluated. The card derives both inequalities from the shipped engine (gauge −27/8 from the
empty term table, per-multiplet weights from the bill), plots the seven archived repairs on top
(w = 1 green, the EDGE point hollow exactly on the boundary), the diagonal with the exact
(27/46, 27/26) interval, and states the invisibility: w(7), w(48) enter neither inequality, so
the largest repair the α column asks for — w(48) = 5.59 — cannot touch the headline.
`make_data.py` reads `su7_repair_space.json` + the txt (a first grab matched the wrong
"w(48) = " line — the control row at 0 — and was tightened to the sentence).
`_test_hierarchy.mjs` 180 → 190: the plane reproduces all seven archived points to 1e-9, each
headline flag is exactly D2 > 0 ∧ D3 < 0, the interval is 27/46–27/26 exact. Build **806 checks
green**, drive 18/18, site clean. THE AGREED LIST OF 2026-08-26 IS COMPLETE: tools 1–8, five
sections → ten, one model → three.

**Bonus pass 2026-08-26 (tenth): the SECOND ANCHOR (vGIQ) as a card in Five dimensions.** The
other in-print anchor route, now on the page: `make_data_hy.py` reads `vgiq_anchor.json/.txt`;
the card recomputes IN THE BROWSER the four critical N_f (exact, = 3C_G/4C_R — their criterion
IS our D > 0), both adjoint potentials from the archived charge lists (α = 2ω, their own
footnote), the minima by numericMin, and the fundamental Polyakov loop at both points. SU(2)
0.25 exact; SU(3) OURS exactly 1/3 on the Z₃ centre (|P| = 0, computed live) against their
printed 0.29 (|P| = 0.168), drawn visibly off the bottom of their own curve — UNRESOLVED, with
the evidence stated (0.29 = ⅓·√3/2 to two digits; their text fixes that normalisation for SU(2)
only). The first drawing shipped UPSIDE DOWN — minima on the peaks — and the screenshot caught
it, as the house demands. `_test_fived.mjs` 19 → 29 (F'(2/3) ~ 1e-40 via dF; |P| pinned to the
archive). Build **816 checks green**. With this, BOTH in-print anchor routes live in the
instrument: the sixth row (hierarchy) and vGIQ (five dimensions).

**Eleventh pass 2026-08-26: the SU(7) ATLAS — a section of its own.** Where the SU(4) atlas
draws 119 tori, here a tile is a curve: `src/modules/atlas.mjs` (`buildAtlas7`) enumerates the
1 286 contents at five multiplets and draws every potential through the six-atom factoring
(windings once per atom per grid point, six multiply-adds per curve point — about a second);
`src/sections/atlas_section.js` draws them on ONE canvas (hit-tested by arithmetic, not 1 286
elements), sorted by α_min, coloured by class (window / false vacuum / breaks outside / no
small-α solution / no breaking), click → numbers → load into the model. The picture is one
sentence: **one green tile out of 1 286, and it is their row (2)** — the anomalies section's
count, seen. `_test_atlas.mjs` (17): the four archived counts of ceiling_ilp.py's N = 5 row land
exactly (1286 / 1 / 1 / 1), the window tile IS row (2)'s bulk with the resolver's own α to 1e-12,
sampled curves against the direct winding sum (float32 storage → 1e-4, stated), and — two
enumerations, one truth — the atlas's 315 / 677 agree with `sweepHierarchy`'s noVacuum /
noSolution. Build **833 checks green**, 11 sections. Rail order: Hierarchy, Atlas, Same
potential?, … Home says eleven computations.

**Twelfth pass 2026-08-26: an OUTSIDE AUDIT read the deployed source and found four real
things — all fixed, each pinned.** (1) `vacuum.true` was `W > 0` under a THEOREM chip and the
words "the true vacuum". [8]'s criterion — and Part VII's own sentence, "sufficient for the
electroweak point to be the deeper one" — only compares the two SYMMETRIC points; the auditor's
counterexample from this page's own tables, `7(+,+) + 48(+,-) + 84(+,+)`, has W = 5/2 and a
branch at F = −0.626 while F = −1.698 at α = 0.566. Reproduced to every digit. The verdict now
has two halves: symmetric (theorem, necessary) and deepest-point (MEASURED, by direct
minimisation of the same F on every render — what the sweep's `notGlobal` already did and the
single-model verdict never consulted); `true` is the conjunction, the chip is VERIFIED, the
section text names the deeper minimum. The paper is unaffected: its sentence is the modest one
and its 9.22 witness was checked on the exact potential. (2) "the largest α their Table 1
reaches" was 0.0836 — OUR α on their rows — against their printed 0.081; both now carried,
`regimeAlphaMax` (ours, the boundary, because that is the closed form's axis) and
`publishedAlphaMax` (theirs), and the sentence says which. (3) The SU(4) calculator minimised
the whole torus and reported `searched: [0, ½]`; `minimise()` now gets `a2max` from the licensed
domain, and drive.mjs still passes 18/18. (4) `validate()` accepted parities of any length;
now exactly two. `_test_hierarchy.mjs` 190 → 203: the counterexample FALSE with the deeper α
named, the five rows and the attained witness re-verdicted, 0.081 read not recomputed, parity
lengths rejected. Changelog entry `2026-08-26-part-vii-true-vacuum-is-not-w-alone.md` (note;
record untouched). Build **846 checks green**. [[a-necessary-condition-not-a-convenient-one]]
[[the-absolving-half-of-a-gate-is-never-tested]]

**Thirteenth pass 2026-08-26: TILE DIFFING in the SU(4) atlas.** `eta.mjs` gained
`spectralSignatures(data, key)` (the odd and even parts of a mode table, as strings) and
`tileDiff(A, data, keyA, keyB)` — A − B pixel by pixel, max and relative gap, `identical`, and
the spectral PREDICTION for the atlas's mode (odd signatures in η-difference, both in V) with an
`agrees` flag: "identical" must mean what the spectra say, or the panel reports a disagreement.
The section's atlas card ends with "Diff two tiles": two selects, or shift-click two tiles;
three thumbnails (A, B, A − B, blank when identical) and a verdict that names the mechanism —
same box + same odd spectrum ⇒ identical η-difference tiles, and the sentence tells the reader
to switch to V to watch them come apart. Opens on the first same-box pair so the claim it exists
to test is on screen without a click. `_test_eta.mjs` 60 → 70: on all 73 same-box pairs the
pixels agree with the spectra in both modes, the identical counts ARE the atlas's oddSame (73)
and evenSame (7), a visibly different same-box pair exists, self-diff is zero, A − B = −(B − A),
unknown keys return null. Build **856 checks green**. That closes the two items the 9 August
handoff left on the eta-meter (an SU(7) atlas; diffing two tiles).

**Fourteenth pass 2026-08-26: a REFEREE REPORT on the deployed repository, and the golden suite
it asked for.** Carles pasted a full referee-style review ("major revisions, positive science";
useful as a *research explorer*, not yet a *reference computational tool*). Its P0s about the
true vacuum, `publishedAlphaMax`, the SU(4) domain and the parity check were the previous pass's
audit and were already live — verified against the served copy before replying. Its remaining
P0 was real and new: **from outside, the instrument has no visible validation.** `ghu-lab` has no
git remote, so a reader of `karlesmarin/ghu-explorer` sees one 542 kB HTML file and the July
builders; the sixteen harnesses and their 856 checks do not exist for them. Fixed by shipping the
evidence with the artifact:
- `build/make_reference.py` extracts Part VII's **Python** engine and emits
  `tests/reference_models.json` — eight contents: the five published rows, the audit
  counterexample, a false vacuum by W, and one that does not break.
- `tests/run.mjs` opens the BUILT page, pulls the engine out of it, evaluates it with no DOM and
  compares moments, W, the closed form, the direct global minimum, m_h and both halves of the
  vacuum verdict. **67 checks, no dependencies, `node tests/run.mjs` from a clone.** Falsified by
  breaking a reference number on purpose (65 ok, 2 failed), then restored.
- It is in the build's own harness list, so the deployed copy can never carry a suite the build
  has not just seen pass; the README gained a "Validation — run it yourself" section that also
  says what the suite does NOT cover (the absolute-scale question: an open problem, not a bug).
- The other-symmetric-point card gained the referee's pedagogical split as a two-row strip:
  *endpoint stability* (theorem, about W) and *global vacuum* (verified here).
**DEPLOY STEP CHANGED**: `tests/run.mjs` and `tests/reference_models.json` must be copied to
`ghu-explorer/tests/` alongside `site/*`, or the public suite goes stale against the page.
Build **923 checks green** (856 + the 67 that ship). `ghu-lab c267b78`/`66d7367`.

**Fifteenth pass 2026-08-26: THE SOURCE TREE IS PUBLIC — `github.com/karlesmarin/ghu-lab`.**
Carles said publish it. What the audit before publishing found and what was done about it:
- **The history could not travel.** A headless-browser profile had been committed once
  (`.shoot-profile-drive/`, 251 files including `Cookies`, `Login Data`, `History`,
  `Trust Tokens`) and removed again; it is gone from the working tree but lives in the old
  commits, and `git filter-repo` is not installed here. So the public repository starts at a
  clean **orphan `main`** — one commit, 90 files, verified to reach zero objects of that profile.
  The pre-public history stays on the local **`master`** branch and **must never be pushed**.
  Nothing narrative is lost: HANDOFF and `changes/` carry it, and both are in the tree.
- **No published file may name the private authoring tree.** Six build scripts and four data
  files carried `...\Curiosity\research\smeft_formalization\...`, and nothing on the deployed
  site had ever named it. `build/sources.py` now resolves that root from `GHU_SOURCES` or from
  `build/sources.local` (git-ignored), and `provenance()` records repo-relative paths, so the
  JSON still says WHICH script produced a number without saying where it sits. Re-audited from
  outside after the push: zero hits for the local layout in any published file. Bonus, and it was
  a referee point: the generators are now runnable by someone else.
- README (what it is, what is checked and against what, how to reproduce the data, the anchor
  caveat, the layout, why the history starts here) + Apache 2.0, matching ghu-explorer, which now
  links to the source from its own table and its validation section.

**Sixteenth pass 2026-08-27: a SECOND OUTSIDE AUDIT, on the corrected code — the verdict had no
third answer.** Carles pasted a review of the public tree at `013566e`. It confirms the four
findings of 2026-08-26 are fixed and finds the correction's own edge, and it is real:

- **`vacuum.true = symmetricOK && deepest !== false`, and `deepest` is `null` when nothing was
  tested.** `null !== false` is `true` in this language, so a content that never reaches the
  minimiser and has W > 0 exported `alpha_min: no electroweak breaking` next to
  `vacuum.true: true`. The auditor's content, built from the page's own coordinates:
  **2 × 7(+,+)** — gauge seed 8D = −27, 2W = −3; each 7(+,+) adds 8D = −6, 2W = +2 ⟹ 8D = −39 < 0
  with 2W = +1 > 0. Reproduced to every digit, and `build/make_reference.py` now emits that row so
  the **Python** engine confirms 8D = −39.00, W = +0.50 independently.
  `true` is now ternary — `{true, false, null}` — beside a named `state`: `true-vacuum`,
  `false-vacuum`, `no-electroweak-breaking`, `no-branch-located`, `undetermined`. The two ways of
  having no subject are kept apart on purpose: D ≤ 0 is not the same fact as "D > 0 but the
  stationarity condition has no small-α solution".
  **The screen was never wrong** — it already said "But D ≤ 0, so there is no interior minimum for
  it to be the vacuum of". The exported object was, and the object is what a third party reads.
  Two UI reads of `vac.true` as a boolean were tightened to `!== false`, or a null would have
  fallen into the false-vacuum branch and dereferenced a null `alpha_global`.
- **The globality half no longer rests on a positional tolerance.** It was
  `|α_global − α_closed| < 0.02 || gap in F negligible`, and the positional half is a guess about
  how wide a basin is, made with an expansion that is good to 0.71 % under their Table 1's largest
  α and to 20 % out at 0.229. New `localMin` in the kernel walks downhill from the closed form to
  the minimum it is *about*, `numericMin` finds the deepest point with no bracket, and the verdict
  is **F against F** at two refined minima — the same procedure `sweepHierarchy` already ran over
  the whole lattice, so the single-model verdict and the sweep now use one instrument. Five
  published rows: local and global agree to < 1e-6. The 2026-08-26 counterexample: 0.0839 vs
  0.5660, F lower by 1.07.
- **Falsified both**, by putting the old boolean back: `_test_hierarchy` 215 ok / 2 failed and the
  shipped `tests/run.mjs` 75 ok / 3 failed, the last of them reading `page true=true` on 2 × 7(+,+).
  Restored. `localMin` also has to prove it is not returning its input: two different starts land
  on the same minimum, and a start in the deep basin returns *that* one.
- The site check that fired was a good one: a changelog title whose first 40 characters contain a
  backtick does not survive into the rendered stream. Titles stay plain prose.
- **And writing that entry found a builder bug that had been there since the first build.**
  `build_site.inline()` escapes an entry's whole text and *then* the code-span rule escaped its own
  group again, so a `<`, `>` or `&` between backticks reached the page as `&amp;lt;` and rendered
  as the literal entity. It had never fired because no entry had ever put one of those three
  characters inside backticks — the half of a converter that handles the awkward character is the
  half nobody exercises. Fixed (the group arrives already escaped), and `_test_site.py` gained
  **"nothing on any page is escaped twice"** with its breaker: 26→28 site checks.

Build **1 109 checks green** (`_test_hierarchy` 203→217, `tests/run.mjs` 67→78), `shoot` 0 console
errors, `drive` 18/18. Changelog entry
`2026-08-27-part-vii-a-verdict-can-have-no-subject.md` (note; affects_record: no — every published
row has a branch and on all five the refined branch minimum IS the global one).
**What the audit raised and did NOT become work here** (Carles's calls): the α normalisation, and
four proposals — an inverse model designer with ILP no-go certificates, a convention microscope for
α, a vacuum phase atlas with a robustness distance, and RGE/finite-T/flavour modules.

**Still open, and both are Carles's calls, not defects:** the α normalisation (a science problem
the papers already state as open — the two in-print routes are in the instrument), and scope —
a Python API, and whether to publish the `ghu-lab` source tree, which would answer three of the
referee's points at once (visible tests, engine/UI separation, extensibility).

---

> State at commit `eab4f23`, 2026-08-09 (evening). Read this first, then `DESIGN.md` for the
> decisions and `SITE.md` for the map the site was built from.

## Where it stands

**Five of five sections built, all five with graphics, and the site around them.** `python build/build_app.py` →
`app/index.html`, one file, nothing fetched, opens from `file://`. **BUILD GREEN at 412 checks**
across nine harnesses, one of which (`_test_surface.mjs`) is the relief's own. The headless shooter reports **0 console errors** on all five sections.

**Every section draws now.** Three of the five were text-only: they were rebuilt here from pages
that had four panels each in `ghu-explorer` and the graphics did not come across. `src/kernel/
surface.mjs` (the relief, ported) and `src/sections/torus_panels.js` (the plan+relief pair, mounted
by three sections) are the machinery; `build/drive.mjs` is the proof that it answers a mouse.

**The site exists.** `python build/build_site.py --legacy ../ghu-explorer/tools-2026-07` → `site/`:
home, one living page per paper (I–VII), the change log, the docs, the editions index, a copy of
the instrument, and the three earlier tools carried over. **26 checks, and each one is also run
against a site broken on purpose** so that no guard in it has gone unfired. **Deployed on 2026-08-09**; what deploying
taught us is below.

## Read this before trusting a number off the page

The instrument's absolute scales are **not settled**, and the page now says so in its first
sentence rather than in a footnote. Row by row, our α against the published α:

| row | 8D | A₄ | ours | theirs | ours/theirs | m_h |
|---|---|---|---|---|---|---|
| (1) | 15 | 258 | 0.0554 | 0.0430 | 1.289 | 143.5 |
| **(2)** | **29** | **271** | **0.0836** | **0.0810** | **1.032** | **125.9** |
| (3) | 9 | 189 | 0.0436 | 0.0210 | 2.077 | 148.1 |
| (4) | 11 | 223 | 0.0469 | 0.0260 | 1.805 | 149.7 |
| (5) | 15 | 255 | 0.0554 | 0.0430 | 1.288 | 144.0 |

Two things follow. The disagreement is **not a constant** — a constant would be a convention and
could be absorbed; 1.03 to 2.08 with no pattern cannot. And row (2), the row the tool opens on, is
the **only** one that agrees and the **only** one whose m_h lands in the 125–127 GeV window. That
default was inherited, not chosen, but naming it "the anchor" gave the most flattering case a
justification it had not earned. It stays — it is the row Part VII's argument walks through — and
the header now says what it is, in a sentence `make_data.py` generates from the rows and refuses to
ship stale.

What escapes the caveat entirely: the **mass ratio**, the **bill in eighths**, the **two arithmetic
laws**. No normalisation enters any of them.

```
python build/build_app.py          # inline → collision guard → edition gate → 8 harnesses
python build/build_app.py --edition   # the frozen edition, into editions/
node   build/shoot.mjs             # headless screenshots of every section + console + which model

python build/make_series.py        # data/series.json, FETCHED from Zenodo, never typed
python build/build_site.py --legacy ../ghu-explorer/tools-2026-07     # → site/, then gates itself
node   build/shoot_site.mjs        # every page, 1280 and 390 px, console + horizontal overflow
```

`app/`, `site/`, `shots/`, the two `.shoot-profile*/` and `__pycache__/` are untracked on purpose:
all of them are regenerated, and `app/index.html` alone would put a 178 kB diff in every commit.

## The five sections

| section | paper | group | what it puts at risk | draws |
|---|---|---|---|---|
| Hierarchy | VII | SU(7) KM25 | the closed form against the numeric minimum on **1 286 contents**, split by whether α is inside the range their table reaches | the potential, the moment plane, the hierarchy surface, the error against α |
| Anomalies & proton | VI | SU(7) KM25 | the escape's price in eighths, on their five rows **and on the whole lattice**; the six channels are declared `unknown`, not omitted | the bill as signed bars, the ladder with its quantum, the two ceilings against content size |
| Selection rule | III | SU(4) AHMN | the rule against a winding sum that never sees (a,b,c): **119, zero disagreements** | the torus, with the half you need not search greyed |
| Model calculator | IV–V | SU(4) AHMN | AHMN's published mass ratio, 1.2045 against 1.2046 | the torus, the vacuum, the cut |
| eta-meter | IV–V | SU(4) AHMN | the closed form against brute force: **119, worst 0.0162 %**; and the atlas, whose blank tiles must be the ones the modes predicted | the torus, the field released on it, and **119 landscapes side by side** |

Each holds **one model per group**; the rail is grouped by family; a model never travels between
groups. Every group opens on a named `anchor` in its data file — the instrument must not open empty.

## The site, and what holds it honest

`src/site/` is the source (a shell, one stylesheet, two body fragments, one hand-written lead for
the unpublished part); `data/series.json` is the record, **fetched from Zenodo's own API** by
`make_series.py` and never typed. A part with no deposition carries `doi: null`, and there is no
code path that prints a number in its place — Parts VI and VII render "not yet deposited".

`_test_site.py` runs thirteen checks and then runs **each of them again against a site broken on
purpose**, so the second half of its output is the proof that the first half means something:
links resolve on disk (so `file://` and a server agree) · no page reaches outside itself (the
Edition gate, reused) · every DOI printed is one the record holds · an undeposited paper prints no
DOI and says so · and links to no archive or repository either · the shipped instrument is
byte-identical to the tested one · the pages and the app share one palette · every part has a page
and every page is a part · every page has a title, a description and a viewport · no substitution
token survived · the home page still says the numbers are not citable · severity and "affects the
record" agree in every entry · every entry appears both in the stream and on its own paper's page.

`build/shoot_site.mjs` then looks at all fifteen pages at 1280 px and at 390 px and reports the
console and any page that slides sideways.

## Looking at it, and using it

Three tools, and they are not the same thing:

```
node build/shoot.mjs        # every section, full height, + console + WHICH model it held
node build/shoot.mjs --page site/app/index.html --out shots/site-app   # the SITE's copy
node build/shoot_site.mjs   # every site page, 1280 and 390 px, + horizontal overflow
node build/drive.mjs        # USES the calculator: real mouse through the DevTools Input domain
```

The second line is not a duplicate. The site's instrument differs from the standalone one by
exactly one element — **the way back to the home page** — and until `--page` existed no shooter
ever opened it: `shoot_site.mjs` skips `app/index.html` on purpose (it cannot drive the rail) and
`shoot.mjs` only knew about the standalone build. `_test_site.py` proves the link is present,
resolves on disk, and that the rest is byte-identical; none of that can see a header that renders
it clipped or invisible. Every run now prints which file it opened and what the way back says.

`drive.mjs` is the one that matters when the panels change. It drives the section with real mouse
events rather than events dispatched from inside the page — which would prove the listeners exist
and nothing about whether the browser reaches them — and asserts the contract: dragging the plan
lands α where it was aimed, α₁ spans twice what α₂ does on the same panel, shift-drag turns without
moving the cursor, the wheel raises, and **none of it touches the model**. 18 checks. It survived
the calculator's migration onto the shared pair without one assertion being edited, which is the
only reason that refactor can be believed.

The Claude-in-Chrome extension is a different mechanism and was not connected in this session; it
is not needed for any of the above, and would only add driving the browser Carles is looking at.

## The results this instrument produced (not just displayed)

- **The selection rule is one bit.** `a+2b+3c ≡ a+c (mod 2)`, and both branches of `degenerate`
  force `a+c` even, so the disjunct never fires: `halfDomain ⟺ a+c even`. Zero exceptions on the
  3375 triples up to 14, of which 399 are degenerate. Not a correction to Part III — a reduction.
- **And the rule bites.** Where it forbids halving, 40 of 60 representations really do lose the
  minimum if you halve anyway, the worst by 45.1 % of |V|. A rule that never bit would protect
  nothing.
- **The η closed form on 119, not five.** Worst 0.0162 % against the winding sum; on the 16 blind
  ones the prediction is zero and the winding sum measures *exactly* zero.
- **The box fixes the η-response, not the landscape — and the page this atlas came from had it the
  other way round.** `predict_shell.html` §4 says "multiplets that share a box share a landscape".
  Measured over the catalogue: of the **73** same-box pairs, **73** share their *odd* spectrum, so
  in η-difference mode their tiles are identical pixel for pixel — and only **7** share the even
  one, so **66** of them are visibly different *potentials*. The true half is the sharper one, and
  it is exactly what Part IV is about.
- **The 16 blank tiles are predicted before they are drawn.** In η-difference mode a tile goes blank
  iff every mode of that multiplet has `A = B` — computed from the modes, then compared against the
  picture, and a disagreement would be reported instead of the result. On SU(4) the three sets
  coincide: declared blind = no box = η-silent, 16 each, zero mismatches. The coincidence is
  *checked*, never leaned on. [[a-missing-datum-is-not-a-zero]]
- **The closed form is a small-α statement, and the lattice shows exactly where it stops.** On all
  1 286 contents of at most five multiplets: 266 have a vacuum, and the closed form is within
  **0.71 %** for α ≤ 0.0836 — the largest α their Table 1 reaches — and within **20.7 %** out to
  α = 0.229. Median **0.099 %** inside that range, which is the paper's own 0.13 % over 272
  *synthetic* contents reproduced on a different set; the 0.83 % overall median is entirely
  extrapolation. And **13** contents are a separate matter, not an error bar: there the small-α
  branch is a genuine minimum but not the deepest point of F — worst at `2×7(+,+) + 28(+,−) +
  48(+,−) + 84(+,+)`, branch at 0.0258, F lower at 0.6570. The first version of this sweep called
  those a 96 % error, which was the sweep subtracting two different objects.
- **Part VI's escape puts a ceiling on Part VII's hierarchy — 3.97 TeV against 10.03.** Donating the
  host costs exactly `10/8` and D must stay positive, so a content can pay **iff `8D ≥ 11`**; 8D is
  odd, so there is no slack. The certified per-rung ceiling is monotone in D and its argmax sits on
  the quantum `8D = 1` — the rung the bill makes unaffordable. Certified by the same exact rational
  dual, `ceiling_ilp.py` §6, and the enumeration to 14 multiplets respects it (best that can pay:
  3 017 GeV). The content that generates the largest hierarchy is exactly the one that cannot pay.
  Neither paper says it: Part VI does not recompute the potential, Part VII imposes no anomaly
  condition. **Scope**: it bounds the content *before* the donation, not the world after.
- **Part VI §7 gets recomputed.** Part VI says in its own words that the modified potential is not
  recomputed there. With the Part VII kernel present it is, labelled `measured`, carrying the
  anchor band, and flagged as beyond what the paper claimed.

## What to do next, in order of what it returns

1. ~~**The atlas.**~~ **Built**, and the port corrected the page it came from twice — see the
   results below. What it still does not have: a way to *diff* two tiles on screen, and no atlas at
   all for SU(7), where a tile would be a curve rather than a torus.

2. ~~**Deploy the site.**~~ **Done, 2026-08-09** — `karlesmarin/ghu-explorer` commits `2358f64`,
   `1b0acf6`, `075556e`. The root serves the home page; `/app/`, the seven papers, changes,
   docs, editions and `tools-2026-07/` all answer 200; and the **served** copy, shot headless
   through `shoot.mjs --url`, gives zero console errors with five sections drawing. Three
   things only the deployment could find, all fixed: `build.py` still wrote onto `/index.html`
   and would have destroyed the site on one run (the three July builders now write into
   `tools-2026-07/`, and each still reproduces its carried page **byte for byte**); the README
   and the repo description still described July; and the inline `data:` favicon was flagged
   by two of our own guards, including the one that recommends `data:` URIs — the rules were
   fixed and re-falsified rather than waived. The reasoning that chose the target still
   stands and is kept here: the target was **not** a new repository: `karlesmarin/ghu-explorer` is public, live,
   and **linked from all five published Zenodo records** (in their notes and as `isSupplementedBy
   … software`). Only the *root* URL is cited externally — checked, with `calculator.html` and
   `predictor.html` appearing nowhere outside that repo — so the root may become the new home, and
   the build already carries all three old pages into `tools-2026-07/` byte for byte so that every
   link inside them still resolves. Copy `site/*` over the working copy, commit, push; Pages is
   already serving it. Two things the site does not have yet and the pages do not claim: **the
   per-paper ledger** (established / corrected / withdrawn / open — the papers already end with
   one, it is not machine-readable yet) and **the figures**.
3. **Close the anchor gap, or characterise it — but read `Curiosity/research/smeft_formalization`
   first, because most of the obvious moves are already dead.** Re-run on 2026-08-09 and
   confirmed: their α is *not* a different minimum of our own potential (`F'(α_theirs) ≠ 0` on all
   five rows, and on row (3) `F'' < 0` there, so their eq. (80) returns no real m_h at their own
   published value); no single coefficient reconciles the columns — forcing one common κ in
   `D = A₂ − κB₂` still misses α by 17.9 % at best and blows the m_h column to +37 %, and adding a
   second knob (a common rescaling of A₄ and G) only reaches 15.5 %; a per-row fermion rescaling
   λ gives five different λ and five different implied g₄ spread over 22 %. That is on top of
   `su7_anchor_mh.py`, `su7_content_dependence.py` and `su7_repair_space.py`, which killed the
   per-representation and per-channel rescalings. **The live routes are the two already in print**:
   the pre-registered sixth row in Part VI, and Part VII's second anchor (von Gersdorff–Irges–
   Quirós, `hep-th/0204223`), which reproduces our criterion exactly and therefore relocates the
   residual away from the potential itself. Do not re-derive any of the above.
4. ~~**A sweep for hierarchy and anomalies.**~~ **Done, both.** Anomalies carries the whole SU(7)
   lattice (1 286 contents at 5 multiplets to 319 769 at 14, with how many land in the Higgs window,
   hold the host, and can still pay for the escape), read from `ceiling_ilp.py`. Hierarchy runs the
   closed form against direct minimisation on all 1 286 in the browser, in about six seconds. All
   five sections now go past their own default.
5. **Scope, which is the real limit** (see the page's own "cannot tell you" panel): two models with
   fixed orbifolds and conventions, and no Python API. Letting a user declare a group/orbifold, or
   exporting the kernel as a callable library, is what would put this in someone's workflow. It is
   a project decision, not a defect.
6. **The five DESIGN.md verifications**, still unrun — Blob workers/WASM under `file://`, free-tier
   limits, arXiv ancillary HTML, CONTUR drill-down, and the charge-cone Hilbert basis novelty.
   **The last two must not be claimed until gated.**
7. Part VII's own remaining work lives in the authoring tree (`GHU_SOURCES`) — the Spanish edition and the
   thermal-holonomy literature gate.

## Traps this repo has already paid for

Every one of these cost a build or a day. They are in the code as comments; this is the index.

- **Internal consistency cannot detect the wrong object.** The first torus port passed 22 true
  internal checks and was the wrong engine — 1.1405 against 1.2046 published. Only an outside
  number caught it. Then the re-port gave 1.2033 because `KMAX` was *typed* as 5 instead of *read*
  as 10.
- **A missing datum is not a zero.** 16 reps had no Part IV box; skipping them printed `M₂ = 0` →
  "invisible to η". Right answer, wrong reason: those 16 happen to be exactly the 16 the catalogue
  declares blind. On the next group it would have lied.
- **Comparing two regions needs one evaluation set.** Scanning the half separately gave it twice
  the resolution and a "loss" of −5.3e-4 that was mesh, not physics.
- **Do not ship a number that comes from a speed knob.** The sweep reported 3 of 119 as "not a
  minimum"; all three are minima, and what it measured was a grid resolution chosen for speed.
- **A test that measures progress fails when you make some.** Twice: counting unbuilt sections, and
  counting unknowns. Both re-expressed as named sets and invariants.
- **A default is a claim about typicality.** The tool opened on the only row that agrees with the
  published α and the only one inside the Higgs window — inherited, never audited, because a
  default looks like configuration rather than content.
- **A guard that has never fired is not a guard.** The collision guard, the edition gate, the id
  check, the render smoke and the anchor check were each proven by breaking something on purpose.
- **An element that exists in only one build is verified by nobody.** The way back to the home page
  is in the site's copy of the instrument and not in the standalone one. `shoot_site.mjs` skips the
  instrument by design, `shoot.mjs` only opened the standalone, and `_test_site.py` can prove a link
  is *present* but not that it *renders*. It was correct all along — and that is luck, not process.
  `--page` closes it, and both shooters now print the way back they found.
- **A shared debugging profile is a shared lock.** Two shooters pointed at different pages still
  wanted the same `.shoot-profile/` and port, so the second run failed trying to delete a directory
  the first browser still held — a tool bug that reads exactly like a broken page. Port and profile
  are now derived from the output directory.
- **A ported picture carries the source page's claims, and its bugs, in a form nobody re-derives.**
  The atlas came from `predict_shell.html` §4 with two things wrong that a screenshot cannot show:
  square tiles over a 2 × 1 torus (α₁ squashed by two, silently — the trap below, paid a third
  time), and a caption asserting same box ⇒ same landscape, which is false for V in 66 of 73 pairs.
  Both were found by *computing* what the caption claimed rather than by looking at the tiles.
- **Two objects subtracted is not an error.** The hierarchy sweep's first run reported a worst case
  of **96 %** and it was not measuring the closed form at all: on that content the small-α branch is
  a perfectly good minimum and the *deepest* point of F is somewhere else entirely. A comparison
  needs both sides to be the same object. The sweep now refines locally from where the closed form
  says the minimum is, and counts "not the global minimum" as its own class with its own sentence.
- **A near-coincidence of counts invites a false comparison.** The lattice has 266 contents with a
  vacuum; the paper quotes a median over 272 synthetic ones. Reading the two side by side, our
  0.83 % looks like it contradicts their 0.13 %. Split by α it is 0.099 % inside their range — the
  same number. The panel says which set is which, in as many words.
- **A field name is a namespace across groups, not inside one.** The SU(7) size curve went in as
  `catalogue`, which in `su4_ahmn.json` already means *the list of multiplets* — and one line of
  `_test_app.mjs` reads `DS.catalogue[0].name`. It survived only because SU(7) also has
  `published_rows` and the `||` short-circuited. Renamed `size_curve`. Two data files are one
  vocabulary; a key that means different things in each is a bug waiting for the group that has
  both. **Paid for on 2026-08-09.**
- **A count of files is not a count of the things they make.** `build_app.py` reported "6 sections
  live" for five, because it counted every entry in `SECTIONS` except `registry.js` — and
  `torus_panels.js` is a shared panel. The number drifted when the code was refactored rather than
  when the thing it measures changed. Now it counts `*_section.js`.
- **Greek uppercases.** `η` under `text-transform:uppercase` is glyph-identical to `H`. Class `.lc`.
- **A CSS rule matches descendants.** `.verdict b` caught every bold word in the explanation, not
  just the title.
- Heredocs eat `\n` and LaTeX/JS payloads. Use Write/Edit, not `python - <<'PYX'`, for anything
  with escapes in it. **Paid for again on 2026-08-09**: a heredoc patch turned `\n` inside
  `build_site.py` into a literal newline and produced an unterminated string.
- **A probe that fires on its own fix is worse than none.** The site's overflow detector first
  reported every element whose box reached past the viewport — which, once wide tables were wrapped
  in a scroll container, meant the *table inside the fix*. It now decides on the document
  (`scrollWidth > clientWidth`) and lists elements only as diagnosis, skipping anything inside
  something that scrolls. Verified by unwrapping a table on purpose and watching it fire.
- **A link is not a claim you get to make for free.** The first site build printed
  `github.com/karlesmarin/su7-hierarchy` for Part VII — a repository that does not exist, invented
  to fill a column. Now a repository link is rendered only for a *published* part; Part VI's name
  comes from `GH_REPO` in `publish_su7.py`, and Part VII's is `null`.
- **A frozen artifact cannot be held to a generated page's standards.** The three carried tools
  have no `<html lang>`, no meta description, and overflow on a phone. They may not be edited, so
  the gates exempt them by name and by reason — and still require them to carry a title and to be
  self-contained.
- **The grid comes from Nyquist, not from taste.** V is a trigonometric polynomial: with q ≤ 2 and
  |k| ≤ 10 it carries 40 cycles across α₁'s period of 2 and 20 across α₂'s period of 1, so it wants
  81 × 41 samples. The square 64 × 64 grid this shipped with was *above* Nyquist in α₂ and *below*
  it in α₁ — aliased in one direction only, and exactly the one the 2:1 domain predicts. Now
  128 × 64. Carles asked "is there a formula to shorten it"; this was the answer.
- **The unit square is not the domain.** Every renderer inherited from `ghu-explorer` projects onto
  `[0,1]²`. Our torus is 2 × 1. Fed to the original, α₁ comes out squashed by two, silently, in a
  picture that looks entirely plausible. `surfaceProjector` now *requires* the aspect and throws
  without it, and `_test_surface.mjs` carries the control that a 2:1 domain projects 2:1 — a control
  that fails against the code it was ported from.
- **A repaint per frame was not the cost; three million cosines were.** The released field ran at
  11 fps. Caching the base image helped by 10 %; making the walkers roll on the *drawn* field —
  which is also the honest thing, since it is the surface in front of you — took it to 60.
- **A shared module makes two sections identical unless each says what it adds.** Migrating the
  calculator onto `torus_panels` gave it the eta-meter's field release for free, and two sections
  became the same panel. The same object seen three times is the point; three panels that look
  alike is not. Each mount now names what *its* section asks of it.
- **Moving a page moves its neighbours' links.** Putting the old selection page in `editions/` and
  the other two at the root broke the relative links between them. All three now live in one
  directory, unchanged.

## 2026-08-29 (sixth pass) — the scan: the four panels chained, and the loop closes

The builder, the spectrum, the anomaly ledger and the boundary-condition classes each answered a
question about **one** model. Nothing walked the space, which is the step a person cannot do by
hand. `src/modules/sweep5d.mjs` + the section `Scan`.

Every boundary condition of SU(N) on S1/Z2 crossed with every bulk content up to a chosen size,
through filters ordered **cheapest first** so the only expensive one -- minimising the potential --
runs on the fewest candidates. The funnel is reported stage by stage, and a survivor **loads into
the builder**, which is the same shared model the other two panels read: the loop closes rather
than ending in a list.

**The headline is the pair of numbers.** 24 surviving boundary conditions that are 16 theories will
be read as 24 results by anyone who does not know to quotient, so both counts are always printed and
every row carries its class. The sweep walks boundary conditions rather than classes on purpose: the
apparent unbroken group is **not** a class invariant, so one representative per class would be
picking an answer.

**Four things the harness caught.** A default that filtered (`needHiggs` defaulted to "any", which
reads as *don't care* and means *must have one*: it discarded two thirds of the space while stage
zero printed the full denominator). An **undecided vacuum reported as a no** -- the minimiser handles
one Wilson-line phase and two, and models with three or more were being filtered out alongside those
whose minimum genuinely sits at a symmetric point; three buckets now, and the undecided are counted
on the page. `Showing 40 of 24`, from deciding "first of its class" inside a second pass -- section
code, which no module harness reaches, so `build/drive.mjs` now drives the panel. And the discipline
that **a filter which is always empty is a bug wearing a result's coat**: each of the four is
exhibited keeping something on its own.

**What the empty conjunction turned out to mean.** On SU(5) the four filters leave 36 pairs and
every one is a **pure adjoint content with no massless scalar** -- the anomaly module's theorem read
backwards, since the adjoint is real and at two multiplets is the only bulk that settles its own
bill. Ask for a Higgs too and SU(5) empties; ask for a *colourless* one and it dies a stage earlier,
because a 3 and a 2 already exhaust SU(5) and leave no block of size 1 to pair with the doublet. One
rank higher, all five filters at once leave survivors.

**What it does not decide.** The group it filters on is the one you *write*, not the one you get:
the physical symmetry is the one at the minimum, which the last filter only samples. Bulk Dirac
fermions only, no brane fields -- so "the bulk pays its own anomaly" means "needs no brane fermion
to be consistent", a much stronger demand than consistency, and failing it excludes nothing.

**Build: 1 449 checks, 24 harnesses, 19 sections.**

## Video manual · 7 October 2026

Two Full HD versions cover all 29 menu entries, 3 Simulator modes and 8 experiment cards in 43 chapters. Source: `tools/video_guide/`; published assets: `media/video/`; site: `video/index.html`. Narration is synthetic (Zira English, Helena Spanish). The existing mathematical app is unchanged. See `docs/video-guide-production.md` for the capture and reproduction workflow.
