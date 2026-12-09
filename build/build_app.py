#!/usr/bin/env python3
"""build_app.py — build the instrument, then refuse to trust it.

  Copyright (c) 2026 Carles Marin. All rights reserved.
  Author: Carles Marin <karlesmarin@gmail.com>  (with Claude, Anthropic, as assistant)

  Inlines the kernel, every section and the shell into one self-contained page; runs the Edition
  gate on the result; re-runs every harness.

Supersedes build_hierarchy.py, which built one section as a page of its own.  That was the right
first step and the wrong end state: five computations over one model must share a shell, or the
user carries the model between them by hand and it stops being one instrument.

  python build/build_app.py [--edition]
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent

# The parent's own stdout is cp1252 on this machine, and the FIRST time a harness went red the
# build died inside `print(r.stdout[-1800:])` on a U+FFFD -- the replacement character its own
# UTF-8 capture had just put there.  A build that crashes while reporting a failure reports
# nothing, which is worse than a build that never checked.  The capture was already fixed; this
# is the other end of the same pipe.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):        # a stdout that cannot be reconfigured is left alone
    pass
sys.path.insert(0, str(HERE))
from user_guides import view_source
from editiongate import check, report                                    # noqa: E402

VERSION = "0.2.2"

# `cite.mjs` before `latex.mjs`, and both after `card.mjs`: the inliner concatenates in this
# order into ONE scope, so a file may only use names the files before it have declared.
KERNEL = ["meta.mjs", "status.mjs", "experiment.mjs", "observables.mjs", "sensitivity.mjs", "higgsrate.mjs", "bundle.mjs", "running.mjs", "model.mjs", "potential.mjs", "canonical.mjs", "screens.mjs",
          "charges.mjs", "multiplets.mjs", "wilson.mjs", "surface.mjs", "resolve.mjs", "card.mjs",
          "cite.mjs", "latex.mjs", "blkt.mjs", "alphabet.mjs", "fibres.mjs", "moves.mjs", "rotations.mjs",
          # rank.mjs before unbroken.mjs: the second calls the first, and one scope means order is the import.
          "rank.mjs", "unbroken.mjs", "tripod.mjs", "torus_twist.mjs"]
VIEW = ["interface_language.js", "quantization_figures.js", "fibre_panels.js", "tower3d.js", "demo.js", "howto.js", "help.js", "neutrino_panel.js", "neutrino_decay_panel.js", "diagnostics_panels.js", "research_panels.js", "matched_profiles.js", "neutral_complex.js", "z_isolation.js", "w_current.js", "boundary_language.js", "boundary_plots.js", "hypothesis_plots.js", "card_demo.js", "card_demos_cards.js", "card_demos_sections.js", "demo_scripts.mjs", "neutrino_research_panel.js", "moment_panels.js", "crossvalidation_panels.js"]
MODULES = ["selection.mjs", "calculator.mjs", "hierarchy.mjs", "anomalies.mjs", "escape.mjs",
           "samepot.mjs", "screen.mjs", "collider.mjs", "atlas.mjs", "eta.mjs", "fived.mjs",
           "spectrum.mjs", "inverse.mjs", "census.mjs", "sun5d.mjs", "bcclass.mjs",
           "cbclass.mjs",
           "spectrum5d.mjs", "anomaly5d.mjs", "vacuum5d.mjs", "smcell.mjs", "brane.mjs",
           "yukawa.mjs",
           "predict.mjs", "reading.mjs", "sweep5d.mjs", "dossier.mjs", "papers.mjs", "particles.mjs",
            "robustness.mjs", "gravitygauge.mjs", "neutrino_ring.mjs", "neutrino_limits.mjs", "neutrino_majoron.mjs", "neutrino_decay.mjs", "higgs_diagnostics.mjs", "su6_maru_nago.mjs", "rs_unification.mjs", "neutrino_flavour.mjs", "neutrino_research.mjs", "thermal_ghu.mjs", "rs_anomaly.mjs", "resonance_xsec.mjs", "rs_fermions.mjs", "xs_lumi_reference.mjs", "xs_limits_reference.mjs", "rf_benchmark_reference.mjs", "tt_cms_reference.mjs", "tts_reference.mjs", "tt_spectrum.mjs", "kk_gluon_lhc.mjs", "higgstools_reference.mjs", "higgstools_adapter.mjs", "external_reference.mjs",
            "thermal_history.mjs", "thermal_history_reference.mjs", "candidate_bounds_reference.mjs", "candidate_bounds.mjs", "candidate_vacua_reference.mjs", "formula_consistency_reference.mjs", "su7_certification_reference.mjs", "moment_diagnostics.mjs", "moment_diagnostics_reference.mjs", "crossvalidation.mjs", "crossvalidation_reference.mjs", "neutral_complex_reference.mjs", "neutral_complex.mjs", "z_isolation_reference.mjs", "z_isolation.mjs", "w_current_reference.mjs", "w_current.mjs", "boundary_research.mjs", "quantization.mjs", "hypothesis_reference.mjs", "hypothesis_compare.mjs", "matched_profiles_reference.mjs", "matched_profiles_certificate.mjs", "matched_profiles.mjs"]
SECTIONS = ["torus_panels.js", "hierarchy_section.js", "inverse_section.js", "census_section.js",
            "atlas_section.js", "samepot_section.js",
            "anomalies_section.js", "escape_section.js", "screen_section.js",
            "collider_section.js", "calculator_section.js", "eta_section.js",
            "selection_section.js", "fived_section.js", "sun5d_section.js",
            "spectrum5d_section.js", "anomaly5d_section.js", "sweep5d_section.js",
            "dossier_section.js", "predict_section.js", "brane_section.js",
            "papers_section.js",
            "bcclass_section.js", "orbifold_section.js", "torus_twist_section.js", "relations_section.js",
            "cbclass_section.js", "blkt_section.js",
            "census_lit_section.js",
            "multiplets_section.js",
            "gravitygauge_section.js", "quantization_section.js", "research_extensions.js", "hypothesis_card.js", "registry.js"]

IMPORT_LINE = re.compile(r'^\s*import\s+[^;]*?from\s+["\'][^"\']+["\']\s*(?:with\s*\{\s*type\s*:\s*["\']json["\']\s*\}\s*)?;?\s*$', re.M)
EXPORT_KW = re.compile(r"^\s*export\s+(?=(?:const|let|var|function|class|async))", re.M)
EXPORT_BLOCK = re.compile(r"^\s*export\s*\{[^}]*\}\s*;?\s*$", re.M)


def strip_modules(src, name):
    out = EXPORT_KW.sub("", EXPORT_BLOCK.sub("", IMPORT_LINE.sub("", src)))
    left = re.search(r"^\s*(?:import|export)\b", out, re.M)
    if left:
        raise SystemExit(f"FATAL: {name} still has module syntax:\n"
                         f"       {out[left.start():left.start() + 90]!r}\n"
                         f"       Teach the inliner this form; do not work around it.")
    return f"/* ---- {name} ---- */\n{out.strip()}\n"


TOP_DECL = re.compile(r"^(?:const|let|var|function|class)\s+([A-Za-z_$][\w$]*)", re.M)


def check_collisions(fragments):
    """The inliner concatenates into ONE scope, so two files declaring the same top-level name is a
    SyntaxError in the browser and a puzzle in a harness.  It is a class of bug the build can see
    and nobody else can, so the build refuses it by name and by file."""
    seen, clashes = {}, []
    for name, src in fragments:
        for m in TOP_DECL.finditer(src):
            n = m.group(1)
            if n in seen and seen[n] != name:
                clashes.append((n, seen[n], name))
            seen.setdefault(n, name)
    if clashes:
        lines = "\n".join(f"       {n!r} declared in both {a} and {b}" for n, a, b in clashes)
        raise SystemExit("FATAL: two inlined files declare the same top-level name; they share one "
                         "scope:\n" + lines +
                         "\n       Rename one, or make it local to its module.")


def read(*parts):
    return (ROOT.joinpath(*parts)).read_text(encoding="utf-8")


def kernel_hash():
    """One digest over the code that PRODUCES NUMBERS, for the provenance block of a card.

    WHAT IT COVERS: `src/kernel/` and `src/modules/`, in the declared order, each file's bytes
    preceded by its name -- so renaming a file moves the digest even if its contents do not.

    WHAT IT DOES NOT COVER, and why that is the right line: sections, views and the shell are
    presentation.  They choose inputs, and the input the user actually gave is already written
    into the card, defaults flagged; they do not change what the arithmetic does with it.  Data
    files are excluded for the same reason -- a card that depends on a reference table says so in
    that result's `source`, which is per-panel and more precise than a global digest would be.

    It is a SHORT digest (16 hex) on purpose: it is an identifier to compare, not a signature to
    defend.  `bundle.mjs` is where a full SHA-256 over sources belongs.
    """
    import hashlib
    h = hashlib.sha256()
    for sub, names in (("kernel", KERNEL), ("modules", MODULES)):
        for name in names:
            h.update(name.encode("utf-8"))
            h.update(b"\0")
            h.update((ROOT / "src" / sub / name).read_bytes())
    return h.hexdigest()[:16]


# The two forms of the header name.  Exported, because build_site.py renders the second one and
# _test_site.py has to be able to normalise one into the other to compare the two builds.
SITE_HEAD = '<link rel="canonical" href="https://karlesmarin.github.io/ghu-explorer/app/index.html">\n'
HOME_PLAIN = "GHU Lab"
HOME_LINKED = '<a href="{href}" data-guide-base="../guide/">&larr; GHU Lab</a>'


def build(edition=False, home=None, out_path=None):
    shell = read("src", "shell", "app_shell.html")
    # Every group is a file, and the page carries all of them.  Adding a third is a line here.
    data = {"su7_km25": json.loads(read("data", "su7_km25.json")),
            "su4_ahmn": json.loads(read("data", "su4_ahmn.json")),
            "su3_hy": json.loads(read("data", "su3_hy.json"))}

    # src/view/ is the view kit: panels a section MOUNTS rather than draws.  It is its own list and
    # its own directory because torus_panels.js proved the shape and then nothing reused it -- it
    # sat among the sections, looking like one, and nineteen sections went on hand-rolling their
    # panels.  A kit the build does not load is not a kit; a kit in the sections directory is a
    # section.  It is inlined with the engine, before any section, so a section can mount it.
    frags = ([(f, strip_modules(read("src", "kernel", f), f)) for f in KERNEL]
             + [(f, strip_modules(view_source(ROOT, f, read("src", "view", f)), f)) for f in VIEW]
             + [(f, strip_modules(read("src", "modules", f), f)) for f in MODULES]
             + [(f, strip_modules(read("src", "sections", f), f)) for f in SECTIONS])
    check_collisions(frags)

    # THE CENSUS IS NOT A GROUP'S DATA.  Every other file in data/ describes one model; this one
    # describes the LITERATURE, so it is a constant of the page rather than a fourth group -- the
    # rail is grouped by model, and a census pretending to be a model would end up in a family.
    census = json.loads(read("data", "census.json"))

    # And the engine carries its own fingerprint, so an exported card can say WHICH arithmetic
    # produced it.  See kernel_hash() for what the digest covers and what it deliberately does not.

    engine = (f'const VERSION = "{VERSION}";\n'
              f'const BUILD = "{datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}";\n'
              f'const KERNEL_HASH = "{kernel_hash()}";\n'
              f'const CENSUS = {json.dumps(census, separators=(",", ":"), ensure_ascii=False)};\n'
              f'const NR_HNL_LIMITS = {read("data", "neutrino_hnl_limits.json")};\n'
              f'const NI_DEEPCORE = {read("data", "icecube_deepcore_reference.json")};\n'
              + "\n".join(src for name, src in frags if name in KERNEL)
              + "\n".join(src for name, src in frags if name in VIEW)
              + "\n".join(src for name, src in frags if name in MODULES))
    sections = "\n".join(src for name, src in frags if name in SECTIONS)
    app = read("src", "shell", "app.js")

    if edition and home:
        raise SystemExit("FATAL: an Edition may not carry a link home. It is archived beside a "
                         "paper and must still make sense when the site is gone.")
    page = (shell
            .replace("/*__DATA__*/null", json.dumps(data, separators=(",", ":"), ensure_ascii=False))
            .replace("__ENGINE__", engine)
            .replace("__SECTIONS__", sections)
            .replace("__APP__", app)
            .replace("__HOME__", HOME_LINKED.format(href=home) if home else HOME_PLAIN))
    if home:
        page = page.replace("</head>", SITE_HEAD + "</head>", 1)
    if edition:
        page=page.replace('const RX_NETWORK_ENABLED=true;', 'const RX_NETWORK_ENABLED=false;')
        page,n=re.subn(r'// rx-app-network-start[\s\S]*?// rx-app-network-end',
                      "throw new Error('This offline Edition has no local-engine connection; import a result instead.');",page)
        if n!=1:raise SystemExit('FATAL: offline scientific bridge replacement did not match exactly once')
    for token in ("__DATA__", "__ENGINE__", "__SECTIONS__", "__APP__", "__HOME__"):
        if token in page:
            raise SystemExit(f"FATAL: {token} survived substitution.")

    if out_path is not None:
        out = pathlib.Path(out_path)
        out.parent.mkdir(parents=True, exist_ok=True)
    else:
        out_dir = ROOT / ("editions" if edition else "app")
        out_dir.mkdir(exist_ok=True)
        out = out_dir / (f"ghu-lab-v{VERSION}.html" if edition else "index.html")
    # Retain the creation minute when every other byte is unchanged. Re-running a
    # check must not invalidate a video captured from the identical instrument.
    # A real source/data/view change still creates a new build and a new hash.
    if out.exists():
        previous = out.read_text(encoding="utf-8")
        normalize = lambda text: re.sub(r'const BUILD = "[^"]*";', 'const BUILD = "";', text, count=1)
        if normalize(previous) == normalize(page):
            page = previous
    out.write_text(page, encoding="utf-8", newline="\n")
    # Sections, not files.  `torus_panels.js` is a shared panel and `registry.js` is the list; when
    # the panel was extracted this line started reporting six sections for five, which is the same
    # class of bug as counting unbuilt sections -- a number that drifts when the code is refactored
    # rather than when the thing it measures changes.
    # ...and a section registered `ready: false` is a FILE that is not a live section.  The comment
    # above warned about exactly this number drifting on a refactor; the first `ready: false`
    # section made it drift on a registration instead, so the count now reads the declaration
    # rather than the directory listing.  The shell's own footer says "N of M sections built" from
    # the same field, and the two must not disagree.
    # AND THE SEARCH HAS TO IGNORE COMMENTS, which cost a red herring on 2026-09-15.  When cbclass
    # went from `ready: false` to `ready: true`, its header kept the phrase while TELLING THE STORY
    # of having been false -- and this counter, which greps the raw text, went on reporting "1
    # listed and not built" for a section that was live.  A counter a comment can fool is a counter
    # that measures prose.  Block and line comments are stripped before the declaration is read.
    files = [s for s in SECTIONS if s.endswith("_section.js")]
    _blk = re.compile(r"/\*.*?\*/", re.S)
    _lin = re.compile(r"^\s*//.*$", re.M)

    def _declares_unbuilt(path):
        src = path.read_text(encoding="utf-8")
        return "ready: false" in _lin.sub("", _blk.sub("", src))

    unbuilt = [s for s in files if _declares_unbuilt(ROOT / "src" / "sections" / s)]
    built = len(files) - len(unbuilt)
    tail = f", {len(unbuilt)} listed and not built" if unbuilt else ""
    print(f"built {out}  ({len(page) / 1024:.1f} kB, one file, nothing external, "
          f"{built} section{'s' if built != 1 else ''} live{tail})")
    return out


# =================================================================================================
# THE BROWSER TIER, and the decision it settles.
# =================================================================================================
# HANDOFF item 2 asked whether `leaks.mjs`, `layout.mjs` and `extremes.mjs` become build gates.
# They now are, in the only shape that survives contact with a real day's work.
#
# NOT as part of every build.  They need Chromium and about two and a half minutes between them,
# and a build slow enough to skip is a build that gets skipped -- at which point the gate is worse
# than absent, because everyone believes it ran.  The failure mode here was never "it is too slow
# to run"; it was "I forgot", and a slow default build does not fix forgetting.
#
# So: `--browser` runs the three, and a STAMP records the fingerprint of every source they saw.
# A default build compares the stamp against the sources it just inlined, and if they differ it
# says so, names how many files moved, and REFUSES THE WORD GREEN -- it prints BUILD GREEN (browser
# tier STALE) instead.  You can still build fast all day; you cannot end the day believing a green
# build covered the browser.
#
# The stamp is a fingerprint of sources, not a timestamp, so touching a file without changing it
# does not go stale and reverting a change un-stales it.  Deliberately NOT fatal to a build and
# deliberately fatal to the word "green": publishing is where a stale browser tier does damage,
# and wiring `--browser` into the publish path is the next step, not this one.
#
# `lifecycle.mjs` joined them on 2026-09-08.  `leaks.mjs` had closed the question of what the page
# KEEPS -- listeners still hanging off window after the rail is walked -- and could not see what
# the page is still DOING: a `setTimeout` chain scheduled by a section that the reader has since
# left.  It is the same defect one turn later, and it threw three `null.textContent` TypeErrors in
# the build that was live when it was written.
#
# AND `drive.mjs` JOINED THEM THE SAME DAY, which is a bigger admission.  It is the oldest browser
# tool here and the only one that presses real controls, and it was never in any tier: it ran when
# somebody remembered.  On 2026-09-08 an outside audit found that `drive.mjs` had a section-by-
# section rule about which export buttons may be shown, checked it for the LaTeX button, and had
# never asked about the card button beside it -- so the card export wrote the shell's model out of
# thirteen sections that hold their own.  The regression that catches it now lives in `drive.mjs`.
# Leaving the only gate for that defect outside every tier would be the same mistake in the same
# week: the header above this list says the failure mode was never "too slow to run", it was
# "I forgot".  It costs about two minutes.
BROWSER_GATES = [("hypothesis_compare.mjs", []), ("leaks.mjs", []), ("layout.mjs", ["--quiet"]), ("extremes.mjs", []),
                 ("lifecycle.mjs", []), ("drive.mjs", []), ("neutrino.mjs", []), ("diagnostics.mjs", []), ("neutrino_decay.mjs", []), ("extensions.mjs", []), ("boundary_research.mjs", []), ("quantization.mjs", []), ("card_help.mjs", []), ("interface_language.mjs", []), ("dynamic_language.mjs", []), ("closure.mjs", []), ("neutrino_research.mjs", []), ("moments.mjs", []), ("crossvalidation.mjs", []), ("guides.mjs", []), ("demos.mjs", [])]
STAMP = HERE / ".browser_gate.json"


def source_fingerprint():
    """A hash per source file the browser gates could possibly be affected by."""
    import hashlib
    out = {}
    for rel in ([f"src/kernel/{f}" for f in KERNEL] + [f"src/modules/{f}" for f in MODULES]
                + [f"src/sections/{f}" for f in SECTIONS] + [f"src/view/{f}" for f in VIEW]
                + ["src/shell/app.js", "src/shell/app_shell.html",
                   # THE BUILDER ITSELF.  It decides what is inlined and in what order, so a change
                   # to it can change the page the browser gates measured.  Leaving it out was a
                   # hole: editing the build would have kept the tier "clean" over a page it had
                   # never seen.  The cost is that touching this file marks the tier stale, which
                   # is the correct answer and clears in one run.
                   "build/build_app.py", "build/user_guides.py", "docs/user-guides.json", "docs/user-guides.es.json", "docs/interface-es.json", "build/neutrino.mjs", "data/neutrino_hnl_limits.json", "data/icecube_deepcore_reference.json", "build/neutrino_research.mjs", "build/diagnostics.mjs", "data/higgs_diagnostics_reference.json", "build/neutrino_decay.mjs", "data/neutrino_decay_reference.json", "build/extensions.mjs", "tools/video_guide/storyboard.json"]):
        p = ROOT / rel
        if p.exists():
            out[rel] = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
    for name, _ in BROWSER_GATES:
        out['build/' + name] = hashlib.sha256((HERE / name).read_bytes()).hexdigest()[:16]
    return out


def run_browser_tier():
    """Run every registered browser gate, then stamp the sources they saw."""
    print(f"\nbrowser tier (Chromium; {len(BROWSER_GATES)} gates):")
    worst = 0
    for name, extra in BROWSER_GATES:
        r = subprocess.run(["node", str(HERE / name), *extra], cwd=ROOT,
                           capture_output=True, encoding="utf-8", errors="replace")
        text = (r.stdout or "").strip()
        tail = [ln for ln in text.split("\n") if ln.strip()][-1:] or ["(no output)"]
        print(f"  {name:<16} {'PASSED' if r.returncode == 0 else '*** FAILED ***':<16} "
              f"{tail[0].strip()[:90]}")
        if r.returncode:
            print((r.stdout or "")[-1200:])
            print((r.stderr or "")[-400:])
        worst = max(worst, r.returncode)
    if worst == 0:
        STAMP.write_text(json.dumps({"when": datetime.datetime.now().isoformat(timespec="seconds"),
                                     "sources": source_fingerprint()}, indent=1), encoding="utf-8")
        print(f"  stamped {STAMP.name}")
    else:
        print("  NOT stamped: a red tier does not certify anything")
    return worst


def browser_staleness():
    """(stale?, message).  A missing stamp is stale -- absence of evidence is not evidence."""
    if not STAMP.exists():
        return True, "never run (no stamp)"
    try:
        old = json.loads(STAMP.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return True, "stamp unreadable"
    new = source_fingerprint()
    moved = sorted(set(old.get("sources", {}).items()) ^ set(new.items()))
    names = sorted({k for k, _ in moved})
    if not names:
        return False, f"clean, last run {old.get('when', '?')}"
    return True, (f"{len(names)} source file{'s' if len(names) != 1 else ''} changed since "
                  f"{old.get('when', '?')}: " + ", ".join(n.split('/')[-1] for n in names[:6])
                  + (" ..." if len(names) > 6 else ""))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--edition", action="store_true")
    ap.add_argument("--skip-tests", action="store_true")
    ap.add_argument("--browser", action="store_true",
                    help="also run every registered Chromium gate and stamp its source fingerprint")
    a = ap.parse_args(argv)

    out = build(a.edition)
    print("\nedition gate:")
    v, w = check(out.read_text(encoding="utf-8"))
    if report(str(out), v, w):
        return 1
    if a.skip_tests:
        print("\ntests skipped by request — do not publish from this build.")
        return 0

    print("\nharnesses (the same mathematics, run outside the page):")
    worst = 0
    tally = []
    for cmd in (["node", "_test_kernel.mjs"], ["node", "_test_card.mjs"],
                ["node", "_test_hierarchy.mjs"],
                ["node", "_test_app.mjs"], ["node", "_test_groups.mjs"], ["node", "_test_wilson.mjs"],
                ["node", "_test_eta.mjs"], ["node", "_test_selection.mjs"],
                ["node", "_test_surface.mjs"], ["node", "_test_escape.mjs"],
                ["node", "_test_samepot.mjs"], ["node", "_test_hypothesis_compare.mjs"], ["node", "_test_screen.mjs"],
                ["node", "_test_multiplets.mjs"],
                ["node", "_test_fived.mjs"], ["node", "_test_collider.mjs"],
                ["node", "_test_atlas.mjs"],
                ["node", "_test_inverse.mjs"], ["node", "_test_census.mjs"],
                ["node", "_test_sun5d.mjs"], ["node", "_test_formula_consistency.mjs"], ["node", "_test_su7_certification.mjs"], ["node", "_test_moment_diagnostics.mjs"], ["node", "_test_crossvalidation.mjs"], ["node", "_test_bcclass.mjs"],
                # NEXT TO ITS SIBLING ON PURPOSE.  `cbclass` is the conjugate half of the same
                # question, and its section is `ready: false` -- but the MODULE and its harness are
                # real and must run, or the module is unguarded code sitting in the tree.  A
                # harness that is not in this list does not exist: the list is written by hand.
                ["node", "_test_cbclass.mjs"],
                ["node", "_test_spectrum5d.mjs"], ["node", "_test_anomaly5d.mjs"], ["node", "_test_boundary_research.mjs"], [sys.executable, "_test_neutral_certificate.py"], [sys.executable, "_test_z_isolation.py"], ["node", "_test_z_isolation.mjs"], [sys.executable, "_test_w_current.py"], ["node", "_test_w_current.mjs"], ["node", "_test_matched_profiles.mjs"], [sys.executable, "_test_matched_certificate.py"], ["node", "_test_quantization.mjs"], [sys.executable, "proof/replay_all.py"],
                ["node", "_test_vacuum5d.mjs"], ["node", "_test_smcell.mjs"],
                ["node", "_test_brane.mjs"],
                ["node", "_test_running.mjs"], ["node", "_test_neutrino_ring.mjs"], ["node", "_test_neutrino_decay.mjs"], ["node", "_test_predict.mjs"], ["node", "_test_yukawa.mjs"],
                ["node", "_test_reading.mjs"],
                ["node", "_test_neutrino_majoron.mjs"], ["node", "_test_su6_maru_nago.mjs"], ["node", "_test_rs_unification.mjs"],
                ["node", "_test_neutrino_flavour.mjs"], ["node", "_test_neutrino_research.mjs"], ["node", "_test_thermal_ghu.mjs"], ["node", "_test_rs_anomaly.mjs"], ["node", "_test_rs_fermions.mjs"], ["node", "_test_resonance_xsec.mjs"], ["node", "_test_kk_gluon_lhc.mjs"], ["node", "_test_tt_spectrum.mjs"], ["node", "_test_demo_scripts.mjs"], ["node", "_test_higgstools.mjs"],
                ["node", "_test_thermal_history.mjs"], ["node", "_test_candidate_bounds.mjs"],
                ["node", "_test_sweep5d.mjs"], ["node", "_test_papers.mjs"],
                ["node", "_test_latex.mjs"], ["node", "_test_blkt.mjs"], ["node", "_test_gravitygauge.mjs"], ["node", "_test_census_lit.mjs"],
                ["node", "_test_dossier.mjs"], ["node", "_test_rank.mjs"], ["node", "_test_observables.mjs"], ["node", "_test_particles.mjs"], ["node", "_test_sensitivity.mjs"], ["node", "_test_higgsrate.mjs"], ["node", "_test_bundle.mjs"], ["node", "_test_robustness.mjs"], ["node", "_test_diagnostics.mjs"],
                # the golden suite that SHIPS with the artifact: the built page against the
                # Python engine of Part VII.  It runs here too, so the deployed copy can never
                # carry a suite the build has not just seen pass.
                ["node", "tests/run.mjs"],
                [sys.executable, "_test_editiongate.py"],
                [sys.executable, "_test_research_build.py"], [sys.executable, "_test_build_reproducibility.py"],
                [sys.executable, "_test_help.py"], [sys.executable, "_test_howto.py"], [sys.executable, "_test_user_guides.py"],
                # the gate on the gate: the browser tier's staleness detector, checked for FIRING
                # and not only for absolving.  Cheap, no Chromium, so it runs every build.
                [sys.executable, "_test_browsergate.py"],
                # the cheap half of the abandoned-work rule.  `lifecycle.mjs` measures nine panels
                # in a browser; this reads all thirty section files, so the next panel to grow a
                # sweep cannot reintroduce the defect somewhere no case looks.
                [sys.executable, "_test_lifecycle.py"],
                # THE RULE THAT USED TO LIVE IN SOMEBODY'S HEAD.  This repository is public and
                # nothing tracked in it may name the private tree it is built from, nor anybody's
                # home directory.  That was enforced by remembering to grep before a push, which
                # is to say enforced sometimes: `data/census.json` had been shipping an absolute
                # path since the commit that added it, and nine browser gates carried a hard-coded
                # user profile that also made them unrunnable by anyone else.  A rule nobody can
                # run decays; this one runs with the build.
                [sys.executable, "_test_privado.py"]):
        # DECODE AS UTF-8, EXPLICITLY.  `text=True` alone uses the machine's ANSI codepage, and on
        # Windows that is cp1252, which has five UNMAPPED bytes (0x81, 0x8D, 0x8F, 0x90, 0x9D).  A
        # harness that prints a character whose UTF-8 encoding contains one of them -- an omega,
        # say -- killed subprocess's reader thread; `stdout` then came back as None WITH
        # returncode 0.  That is the dangerous shape: the output vanishes and the exit status
        # still looks fine, so the only reason this was ever noticed is that the next line
        # happened to call .strip() on it.  Had the crash landed after the pass/fail check, a RED
        # harness could have been reported green.  It also explains the mojibake this build has
        # been printing since the first day.
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True,
                           encoding="utf-8", errors="replace")
        if r.stdout is None:
            raise SystemExit(f"FATAL: captured no output at all from {' '.join(cmd)}. That is a "
                             f"broken capture, not a passing harness, and this build refuses to "
                             f"call it either.")
        tail = [ln for ln in r.stdout.strip().split("\n") if ln.strip()][-1:] or ["(no output)"]
        # a harness that dies on an assertion writes to stderr only: it printed "(no output)" beside
        # the passing ones, and only the final exit status said otherwise (10 October)
        print(f"  {cmd[-1]:<24} {('FAILED (exit %d) ' % r.returncode) if r.returncode else ''}{tail[0].strip()}")
        if r.returncode and r.stderr:
            print(r.stderr[-1800:])
        # THE TOTAL, MEASURED RATHER THAN REMEMBERED.  README.md quotes a count of checks and of
        # harnesses, and quoted "1 805 across 35" for weeks after it was neither -- the same defect
        # the home page had, in the one file a reader opens first.  The build now prints what it
        # actually ran, so keeping the sentence true is reading one line rather than counting
        # forty-five harnesses by hand.
        # "N ok", "N checks pass" AND "N passed".  The third was missing and the count published
        # in README.md was short by everything two harnesses do: `_test_eta` (75) and
        # `_test_selection` (53), 128 checks that ran, passed, and were never counted -- because
        # of how their last line is phrased and nothing else.  A tally that measures its own
        # wording is not a tally.
        m = re.search(r"\b(\d+)\s+(?:ok\b|checks pass|passed\b)", tail[0])
        tally.append((cmd[-1], int(m.group(1)) if m else 0))
        worst = max(worst, r.returncode)
        if r.returncode:
            print(r.stdout[-1800:])

    print(f"\n  {sum(n for _, n in tally)} checks across {len(tally)} harnesses "
          f"(the number README.md quotes)")

    if a.browser:
        worst = max(worst, run_browser_tier())
    stale, why = browser_staleness()

    if worst:
        print("\n*** BUILD RED — do not publish ***")
    elif stale:
        print(f"\nbrowser tier: STALE — {why}")
        print("BUILD GREEN (browser tier STALE — run: python build/build_app.py --browser)")
    else:
        print(f"\nbrowser tier: {why}")
        print("BUILD GREEN")
    return worst


if __name__ == "__main__":
    sys.exit(main())
