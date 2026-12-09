#!/usr/bin/env python3
"""build_site.py — the pages around the instrument, and the gates that keep them honest.

  Copyright (c) 2026 Carles Marin. All rights reserved.
  Author: Carles Marin <karlesmarin@gmail.com>  (with Claude, Anthropic, as assistant)

  Renders site/ from data/series.json, changes/*.md and src/site/*: the home page, one living page
  per paper, the change log, the docs, the editions index, and a copy of the instrument.

      python build/build_site.py
      python build/build_site.py --legacy ../ghu-explorer/tools-2026-07

  (`--legacy` names the directory holding the three July 2026 pages by their original file
  names.  Before the site was deployed that was the root of the published repository; since
  2026-08-09 the root serves the home page and the three live under tools-2026-07/, so the
  path now ends there.  Pointing it at the root builds a site whose "carried" pages are the
  home page itself, and the link check catches it -- as it did on 2026-08-26.)

Three rules decide everything here, and each is enforced rather than intended.

  1. **No page may print a DOI that data/series.json does not hold.**  A DOI is a claim about a
     permanent record; a hand-typed one is the cheapest way to make that claim falsely.  Parts
     without a record render "not yet deposited" and there is no branch that can print a number.
  2. **Every link must resolve on disk**, so the site works identically from `file://` and from a
     web server.  That is why every href ends in an explicit `index.html`: a bare directory link
     is a 404 under `file://`, and nobody notices until a reader does.
  3. **Nothing external.**  No font, no CDN, no analytics.  The pages carry links to other sites,
     which is different from depending on them; the gate in _test_site.py knows the difference.

`--legacy` takes the tools-2026-07 directory in the published ghu-explorer checkout and carries its three
pages into the new site *at the URLs they already have*, because five Zenodo records point at that
host.  A link in a published record is not ours to break.
"""
import argparse
import hashlib
import datetime
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_app                                                            # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE_SRC = ROOT / "src" / "site"
OUT = ROOT / "site"

# Where the instrument's header points on the site.  One constant, read by the build and by the
# gate, so the two cannot disagree about what the difference between the two copies is.
APP_HOME = "../index.html"

# The keys are the numerals as the series names them, and the values only order them.  IX is
# two papers, so it is two entries: the numeral is a NAME here, not an arithmetic.
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8,
         "IX-A": 9, "IX-B": 10}
SLUG = {n: "part-" + n.lower() for n in ROMAN}

SEVERITIES = {
    "note":        ("a clarification; no number moves", False),
    "extension":   ("new material; the record is still correct", False),
    "correction":  ("a number or a statement moves", True),
    "withdrawal":  ("a claim is retracted", True),
}

SECTION_NAMES = {
    "selection": "selection rule",
    "calculator": "model calculator",
    "eta": "eta-meter",
    "anomalies": "anomalies &amp; proton",
    "escape": "escape from proton decay",
    "hierarchy": "hierarchy",
    "samepot": "same potential?",
    "screen": "screen a table",
    "fived": "five dimensions",
    "collider": "collider",
    "atlas7": "atlas",
    "inverse": "design a scale",
    "census": "count a rung",
    "orbifold": "classify an orbifold",
    "torus-twist": "read a torus twist",
    "relations": "name the relations",
}


# ------------------------------------------------------------------ tiny, total renderers

class Sanitiser(HTMLParser):
    """Zenodo's abstracts are HTML we did not write.  Keep the handful of tags that carry meaning,
    drop the rest to their text.  Not a security boundary — the input is our own archive — but a
    guarantee that a stray <div style> from an upload never redecorates a page."""
    KEEP = {"p", "strong", "em", "b", "i", "ul", "ol", "li", "br", "sub", "sup", "code", "a"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag not in self.KEEP:
            return
        if tag == "a":
            href = dict(attrs).get("href", "")
            if not href.startswith(("http://", "https://", "mailto:")):
                return                                  # a relative link out of an abstract is a
            self.out.append(f'<a href="{html.escape(href)}">')   # dangling one; drop it to text
        else:
            self.out.append(f"<{tag}>")

    def handle_endtag(self, tag):
        if tag in self.KEEP and tag != "br":
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        self.out.append(html.escape(data, quote=False))

    def handle_entityref(self, name):
        self.out.append(f"&{name};")

    def handle_charref(self, name):
        self.out.append(f"&#{name};")

    def text(self):
        return "".join(self.out).strip()


def sanitise(fragment):
    s = Sanitiser()
    s.feed(fragment or "")
    s.close()
    return s.text()


INLINE = [
    # ESCAPED ONCE, NOT TWICE.  `inline()` escapes the whole text before these rules run, so the
    # group this matches is ALREADY escaped; calling html.escape on it again turned a `<` inside a
    # code span into `&amp;lt;` and rendered the entity itself on the page.  It never fired until
    # 2026-08-27, because no entry had ever put a `<`, `>` or `&` between backticks -- the first
    # one that did was the entry about a boolean that could not say "not asked".
    (re.compile(r"`([^`]+)`"), lambda m: f"<code>{m.group(1)}</code>"),
    (re.compile(r"\*\*([^*]+)\*\*"), lambda m: f"<strong>{m.group(1)}</strong>"),
    (re.compile(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])"), lambda m: f"<em>{m.group(1)}</em>"),
]


def inline(text):
    """The only markup the change log is allowed to use.  Escaped first, so a stray < in a
    changelog entry can never open a tag."""
    out = html.escape(text, quote=False)
    for rx, fn in INLINE:
        out = rx.sub(fn, out)
    return out


def read_entry(path):
    """One change: `--- key: value ---` front matter, then `what` / `why` / `so` blocks written as
    a definition list, which is what they are."""
    src = path.read_text(encoding="utf-8")
    if not src.startswith("---"):
        sys.exit(f"FATAL: {path.name} has no front matter.")
    _, fm, body = src.split("---", 2)
    meta = {}
    for line in fm.strip().splitlines():
        if ":" not in line:
            sys.exit(f"FATAL: {path.name}: front-matter line without a colon: {line!r}")
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()

    blocks, key, buf = [], None, []
    for line in body.strip().splitlines():
        if re.fullmatch(r"[a-z]+", line.strip()) and not line.startswith((" ", ":")):
            if key:
                blocks.append((key, "\n".join(buf).strip()))
            key, buf = line.strip(), []
        elif line.startswith(":"):
            buf.append(line[1:].strip())
        else:
            buf.append(line.strip())
    if key:
        blocks.append((key, "\n".join(buf).strip()))
    if [k for k, _ in blocks] != ["what", "why", "so"]:
        sys.exit(f"FATAL: {path.name} must answer exactly what / why / so, in that order; "
                 f"it has {[k for k, _ in blocks]}.")

    for need in ("date", "part", "severity", "affects_record", "title"):
        if need not in meta:
            sys.exit(f"FATAL: {path.name} has no {need}.")
    if meta["severity"] not in SEVERITIES:
        sys.exit(f"FATAL: {path.name} has severity {meta['severity']!r}; "
                 f"the four are {sorted(SEVERITIES)}.")
    # A CHANGE MAY BELONG TO NO PART, and that had to become sayable the day the instrument grew a
    # section that is not about a paper of ours -- the general SU(N) builder answers a question
    # nobody in this series asked.  `part: instrument` is the only other admissible value, and it
    # is a NAME rather than an empty field, so a missing part is still the error it was.
    if meta["part"] not in ROMAN and meta["part"] != "instrument":
        sys.exit(f"FATAL: {path.name} names part {meta['part']!r}, which is neither a part of the "
                 f"series nor 'instrument'.")
    datetime.date.fromisoformat(meta["date"])
    forces = SEVERITIES[meta["severity"]][1]
    says = meta["affects_record"].lower() in ("yes", "true")
    if forces != says:
        sys.exit(f"FATAL: {path.name} is a {meta['severity']} but says affects_record: "
                 f"{meta['affects_record']}. A {meta['severity']} "
                 f"{'requires' if forces else 'does not require'} a new frozen version, and the "
                 f"log may not disagree with its own table.")
    meta["blocks"] = blocks
    meta["file"] = path.name
    return meta


def paras(text):
    return "".join(f"<p>{inline(p)}</p>" for p in re.split(r"\n\s*\n", text) if p.strip())


# ------------------------------------------------------------------ the sources

def load_defaults():
    """The defaults table, parsed out of the one file allowed to declare a default."""
    src = (ROOT / "src" / "kernel" / "model.mjs").read_text(encoding="utf-8")
    block = re.search(r"export const DEFAULTS = \{(.*?)\n\};", src, re.S)
    if not block:
        sys.exit("FATAL: no DEFAULTS block in model.mjs; the docs page may not invent one.")
    rows = re.findall(
        r'"([\w.]+)":\s*\{\s*value:\s*(.+?),\s*units:\s*"([^"]*)",\s*source:\s*"([^"]*)"\s*\}',
        block.group(1))
    if len(rows) < 4:
        sys.exit(f"FATAL: parsed {len(rows)} defaults out of model.mjs; the parser has drifted "
                 f"from the file. Fix the parser — do not ship a short table.")
    return rows


def load_groups():
    out = []
    # NOT EVERY FILE IN data/ IS A GROUP.  `series.json` is the record of the papers, and
    # `census.json` is about the LITERATURE rather than about a model -- neither has a group, an
    # orbifold or a source paper, and the loader below would be right to refuse them.  Named here
    # rather than skipped by a shape test, so a new group file that is merely malformed still
    # fails loudly instead of being quietly taken for one of these.
    # H185 stores independently checked spectral roots, not a fourth published group.
    NOT_A_GROUP = {
        "series.json", "census.json", "h185_reference.json",
        # Experimental references and independent numerical checks have no orbifold record.
        "extensions_independent_reference.json", "higgs_diagnostics_reference.json",
        "higgstools_sm_reference.json", "higgstools_validation.json",
        "neutrino_decay_reference.json", "neutrino_hnl_limits.json",
        "neutrino_majoron_reference.json", "neutrino_ring_reference.json",
        "neutrino_research_reference.json", "icecube_deepcore_reference.json",
        "thermal_case1_phasetracer.json", "thermal_case2_phasetracer.json",
        "thermal_history_case1.json", "thermal_history_case2.json",
        "thermal_crossvalidation.json", "uncertainty_budget.json",
        "moment_diagnostics.json", "lhc_higgs_mass_reference.json",
        "candidate_bounds.json", "candidate_vacua.json",
        "formula_consistency_probe.json", "formula_consistency_reference.json",
        # 10 October: KK gluon at the LHC (pinned HEPData tables, luminosities, references)
        "hepdata_atlas_ins3094414_fig10c.json", "hepdata_atlas_ins3094414_fig10c.meta.json",
        "hepdata_cms_ins1764471.meta.json", "hepdata_cms_ins1764471_narrow_qq.json",
        "hepdata_cms_ins1764471_spin1_qq.json", "hepdata_cms_ins1901295.meta.json",
        "hepdata_cms_ins1901295_parton_abs_ttm.json", "hepdata_cms_ins1901295_parton_abs_ttm_covariance.json",
        "hepdata_cms_ins1901295_parton_norm_ttm.json", "hepdata_cms_ins1901295_parton_norm_ttm_covariance.json",
        "parton_lumi_13TeV.json", "pdf_systematic_cteq6l1.json", "rs_benchmark_cghnp2008.json",
        "rs_fermions_reference.json", "tt_spectrum_reference.json", "boundary_research_reference.json",
    }
    for p in sorted((ROOT / "data").glob("*.json")):
        if p.name in NOT_A_GROUP:
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        src = d["source"]
        out.append({
            "id": d["id"], "group": d["group"], "orbifold": d["orbifold"]["name"],
            # the two data files disagree on the key, because one cites one paper and the other
            # cites three.  Read both rather than making one of them lie.
            "source": src.get("paper") or src["papers"], "file": p.name,
            "anchor": d.get("anchor", {}).get("label", "—"),
            "caveat": d.get("anchor", {}).get("caveat", ""),
        })
    if not out:
        sys.exit("FATAL: no group data files found.")
    return out


def anchor_sentence(groups):
    """The site's first warning is generated from the data, not typed, so it cannot go stale while
    the numbers behind it move."""
    for g in groups:
        if g["caveat"]:
            return (f"Our &alpha; does not reproduce the published &alpha; of {g['source']}, and "
                    f"the disagreement is <strong>not a constant</strong> &mdash; so it is not a "
                    f"convention that could be absorbed. Every absolute scale on this site "
                    f"(TeV, GeV) inherits that open question and is <strong>not citable</strong> "
                    f"until it closes. What escapes it entirely, because no normalisation enters "
                    f"them: the mass ratio, the bill in eighths, and the two arithmetic laws. "
                    f"The instrument states this in its own header and carries a permanent "
                    f"&ldquo;what this cannot tell you&rdquo; panel; the reasoning is in "
                    f"<a href=\"changes/index.html\">the log</a>.")
    sys.exit("FATAL: no anchor caveat in any data file. Either the gap closed — in which case "
             "delete this gate deliberately — or a data file lost its caveat.")


NUMWORD = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
           "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen",
           "eighteen", "nineteen", "twenty", "twenty-one", "twenty-two", "twenty-three",
           "twenty-four", "twenty-five", "twenty-six", "twenty-seven", "twenty-eight",
           "twenty-nine", "thirty"]


def numword(n):
    """The house voice spells small numbers out.  A count that has to be re-typed as a word is a
    count that will go stale as a word, so the word is generated too."""
    return NUMWORD[n] if 0 <= n < len(NUMWORD) else str(n)


REG_ENTRY = re.compile(r"\{\s*\.\.\.([A-Z0-9_]+_SECTION)[^}]*?family:\s*\"([^\"]+)\"", re.S)
REG_MODELS = re.compile(r"const MODEL_FAMILIES\s*=\s*\[(.*?)\]", re.S)


def site_counts():
    """WHAT THE INSTRUMENT ACTUALLY HOLDS, counted from the registry rather than remembered.

    The home page said "One bulk model, eleven computations over it" and "Seven papers" for months
    after both had stopped being true -- it was three models, twenty-seven panels and ten records,
    and nothing could notice because the numerals were words inside a sentence.  `_test_site.py`
    checked that the page kept its honesty sentence; no gate had ever been asked whether the page
    kept its arithmetic.

    Counted here, substituted as tokens, and gated: a page may not state a count this function does
    not return.  Every name in MODEL_FAMILIES must match a family that exists, so renaming a family
    stops the build instead of quietly shrinking the total."""
    src = (ROOT / "src" / "sections" / "registry.js").read_text(encoding="utf-8")
    body = src[src.index("const SECTIONS = ["):]
    entries = REG_ENTRY.findall(body)
    if len(entries) < 20:
        sys.exit(f"FATAL: read only {len(entries)} section registrations — the registry's shape "
                 f"changed and this count is no longer measuring what it claims to.")

    families = list(dict.fromkeys(f for _, f in entries))
    m = REG_MODELS.search(src)
    if not m:
        sys.exit("FATAL: registry.js has no MODEL_FAMILIES — the home page's model count has "
                 "nothing to stand on.")
    models = re.findall(r'"([^"]+)"', m.group(1))
    unknown = [x for x in models if x not in families]
    if unknown:
        sys.exit(f"FATAL: MODEL_FAMILIES names {unknown!r}, which is not a family in the registry. "
                 f"A family was renamed and the model count silently lost it.")

    # A section registered `ready: false` is LISTED and not built -- the registry's own rule -- so
    # it is not one of the panels the page offers a reader.
    notready = sum(1 for p in sorted((ROOT / "src" / "sections").glob("*_section.js"))
                   if re.search(r"^\s*ready:\s*false", p.read_text(encoding="utf-8"), re.M))
    panels = len(entries) - notready

    # Embedded experiments and Simulator model choices are separate inventories
    # inside the navigation entries, so never add them to the menu-section count.
    experiments = (ROOT / "src" / "sections" / "research_extensions.js").read_text(encoding="utf-8")
    experiment_count = len(re.findall(r"^rxAttach\(\w+,\w+\);", experiments, re.M))
    simulator = (ROOT / "src" / "sections" / "predict_section.js").read_text(encoding="utf-8")
    selector = re.search(r'<select[^>]*id="prModel"[^>]*>(.*?)</select>', simulator, re.S)
    if not selector:
        sys.exit("FATAL: cannot locate the Simulator model selector for the site inventory")
    simulator_modes = len(re.findall(r'<option value="[^"]+">', selector.group(1)))

    parts = json.loads((ROOT / "data" / "series.json").read_text(encoding="utf-8"))["parts"]
    # IX went out as two records under one part number, so the records and the parts are different
    # counts and the page says both rather than picking whichever reads better.
    numerals = [p["numeral"] for p in parts]
    stems = [n.split("-")[0] for n in numerals]
    # WHICH PART WENT OUT AS MORE THAN ONE RECORD.  Derived, because the sentence explaining why
    # the two totals differ carries a number too, and a hand-typed "two" there is the same defect
    # one clause later -- the gate below catches it, which is how this line came to exist.
    split = sorted({s for s in stems if stems.count(s) > 1}, key=stems.index)
    out = {
        "__N_PANELS__": numword(panels),
        "__N_EXPERIMENTS__": numword(experiment_count),
        "__N_SIMULATOR_MODES__": numword(simulator_modes),
        "__N_MODELS__": numword(len(models)),
        "__N_FAMILIES__": numword(len(families)),
        "__N_RECORDS__": numword(len(numerals)),
        "__N_PARTS__": numword(len(set(stems))),
        "__N_SPLIT__": numword(max((stems.count(s) for s in split), default=0)),
    }
    # A generated word still has to start a sentence, and "The instrument. twenty-seven panels"
    # is the kind of seam that makes generated prose look generated.
    out.update({k[:-2] + "_C__": v.capitalize() for k, v in list(out.items())})
    # the clause vanishes rather than reading "Part  went out as zero" the day the series stops
    # having a split part
    out["__SPLIT_CLAUSE__"] = (
        f" &mdash; Part {split[0]} went out as {out['__N_SPLIT__']}" if split else "")
    return out


# ------------------------------------------------------------------ rendering

TABLE_RX = re.compile(r"<table>.*?</table>", re.S)


def page(shell, css, *, title, desc, body, depth, here, build):
    root = "../" * depth
    # Every table gets a scroll container.  Done here rather than at each call site so that a table
    # added later cannot forget it -- on a phone an unwrapped one pushes the whole page sideways.
    body = TABLE_RX.sub(lambda m: f'<div class="tw">{m.group(0)}</div>', body)
    out = (shell
           .replace("__CSS__", css)
           .replace("__TITLE__", html.escape(title))
           .replace("__DESC__", html.escape(desc, quote=True))
           .replace("__BODY__", body)
           .replace("__BUILD__", build)
           .replace("__ROOT__", root))
    for key in ("APP", "PAPERS", "CHANGES", "DOCS", "EDITIONS", "VIDEO", "GUIDE"):
        out = out.replace(f"__NAV_{key}__", ' aria-current="page"' if key == here else "")
    left = re.search(r"__[A-Z_]+__", out)
    if left:
        sys.exit(f"FATAL: {left.group(0)} survived substitution on page {title!r}.")
    return out


# The archived titles carry "(Part III)" at the end, because a Zenodo record has to stand alone.
# Here the numeral is already the first thing on the line, so the suffix would print twice.
PART_SUFFIX = re.compile(r"\s*\(Part\s+[IVXLC]+\)\s*$")


def title_of(part):
    return PART_SUFFIX.sub("", part["title"]).strip()


def status_chip(part):
    if part["status"] == "published":
        return '<span class="chip thm">published</span>'
    if part["status"] == "in press":
        return '<span class="chip ver">in press</span>'
    return '<span class="chip unk">draft</span>'


def series_table(parts, changes, depth=0):
    # Cards, as on the papers index of the user site: the whole card opens the paper page, the
    # DOI pill stays its own link to the record.  One hue per part, spread around the wheel.
    root = "../" * depth
    cards = []
    for i, p in enumerate(parts):
        n = p["numeral"]
        cnt = sum(1 for c in changes if c["part"] == n)
        doi = (f'<a class="pill" href="https://doi.org/{p["doi"]}" title="{p["doi"]}">🗄️ Zenodo</a>'
               if p["doi"] else '<span>not yet deposited</span>')
        date = (f'<time datetime="{html.escape(p["date"])}">{html.escape(p["date"])}</time>'
                if p.get("date") else "")
        cards.append(
            f'<article class="pcard" style="--h:{(198 + 37 * i) % 360}">'
            f'<p class="ptop"><span class="pnum">PART {n}</span>{date}</p>'
            f'<h3><a href="{root}papers/{SLUG[n]}/index.html">{html.escape(title_of(p))}</a></h3>'
            f'<p class="pfoot">{status_chip(p)}{doi}'
            f'<span>{cnt} change{"s" if cnt != 1 else ""}</span></p>'
            + (f'<details class="more"><summary>Show more</summary>'
               f'<div class="abstract">{p["abstract_html"]}</div></details>'
               if p.get("abstract_html") else "")
            + '</article>')
    return f'<div class="pgrid">{"".join(cards)}</div>'


def entry_html(c, depth, with_part=True):
    root = "../" * depth
    # a change with no part has no paper page to link to, and says so instead of linking nowhere
    part = ("" if not with_part
            else f'<a href="{root}papers/{SLUG[c["part"]]}/index.html">Part {c["part"]}</a> &middot; '
            if c["part"] in SLUG else "the instrument &middot; ")
    affects = ("affects the record: <strong>YES</strong>"
               if SEVERITIES[c["severity"]][1] else "affects the record: no")
    verify = (f'<dt>check</dt><dd>{inline(c["verify"])}</dd>' if c.get("verify") else "")
    body = "".join(f"<dt>{k}</dt><dd>{paras(v)}</dd>" for k, v in c["blocks"])
    return (f'<div class="entry"><div class="hd">'
            f'<span class="dt">{c["date"]}</span>'
            f'<span class="sev-{c["severity"]}" style="font-weight:650;font-size:12.5px;'
            f'text-transform:uppercase;letter-spacing:.05em">{c["severity"]}</span>'
            f'<span style="font-size:12.5px;color:var(--ink3);margin-left:auto">{part}{affects}'
            f'</span></div>'
            f'<h3>{inline(c["title"])}</h3><dl>{body}{verify}</dl></div>')


def paper_page(p, changes, build, shell, css):
    n = p["numeral"]
    mine = [c for c in changes if c["part"] == n]
    lead_file = SITE_SRC / "leads" / f"{SLUG[n]}.html"

    if p["doi"]:
        rec = (f'<div class="row frozen"><span class="k">version of record</span>'
               f'<span><a href="https://doi.org/{p["doi"]}">{p["doi"]}</a> &middot; '
               f'{p["version"] or "v1"}, {p["date"]} &middot; frozen, and it stays frozen</span>'
               f'</div>')
    elif p["status"] == "in press":
        rec = ('<div class="row frozen"><span class="k">version of record</span>'
               f'<span><strong>not yet deposited</strong> &mdash; scheduled for {p["date"]}. '
               'No DOI exists yet, so none is printed here.</span></div>')
    else:
        rec = ('<div class="row frozen"><span class="k">version of record</span>'
               '<span><strong>none</strong> &mdash; this paper is a draft. Nothing on this page '
               'is citable.</span></div>')

    if mine:
        last = max(c["date"] for c in mine)
        kinds = {}
        for c in mine:
            kinds[c["severity"]] = kinds.get(c["severity"], 0) + 1
        detail = ", ".join(f"{v} {k}{'s' if v != 1 else ''}" for k, v in sorted(kinds.items()))
        living = (f'<span>living &middot; last updated {last} &middot; {len(mine)} change'
                  f'{"s" if len(mine) != 1 else ""} ({detail}) &rarr; '
                  f'<a href="#changes">below</a></span>')
    else:
        living = "<span>living &middot; nothing logged against this paper yet</span>"
    rec += f'<div class="row living"><span class="k">this page</span>{living}</div>'

    if p.get("abstract_html"):
        abstract = f'<h2>Abstract</h2><div class="abstract">{sanitise(p["abstract_html"])}</div>'
    elif lead_file.exists():
        abstract = (f'<h2>What it says</h2><div class="abstract">'
                    f'{lead_file.read_text(encoding="utf-8").strip()}</div>')
    else:
        abstract = ('<h2>Abstract</h2><p class="sub">Not reproduced here: this paper has no '
                    'archived record yet, and this page does not hold text the archive cannot '
                    'confirm.</p>')

    if p["sections"]:
        names = ", ".join(SECTION_NAMES[s] for s in p["sections"])
        app = (f'<div class="note"><strong>This paper is behind the {names} '
               f'{"sections" if len(p["sections"]) > 1 else "section"} of the instrument.</strong> '
               f'&nbsp;<a href="../../app/index.html">Open it &rarr;</a></div>')
    else:
        app = ('<p class="sub">This paper has no section of its own in the instrument; its results '
               'enter through the group data the other sections use.</p>')

    dl = ['<dl class="dl">']
    if p["doi"]:
        dl += [f'<dt>archive</dt><dd><a href="https://doi.org/{p["doi"]}">Zenodo &mdash; PDF, '
               f'scripts and ancillary archive</a> (concept DOI: always the latest version)</dd>']
        if p.get("version_doi"):
            dl += [f'<dt>this version</dt><dd><a href="https://doi.org/{p["version_doi"]}">'
                   f'{p["version_doi"]}</a></dd>']
    else:
        dl += ['<dt>archive</dt><dd>none yet</dd>']
    # A repository link is only printed for a paper that has one.  Until a paper is deposited its
    # repository does not exist, and a 404 in a "downloads" list is a claim that failed silently.
    if p["status"] == "published" and p["repo"]:
        dl += [f'<dt>code</dt><dd><a href="https://github.com/karlesmarin/{p["repo"]}">'
               f'github.com/karlesmarin/{p["repo"]}</a></dd>']
    elif p["repo"]:
        dl += [f'<dt>code</dt><dd>will be <code>github.com/karlesmarin/{html.escape(p["repo"])}'
               f'</code>, created with the record. It does not exist yet, so it is not a link.</dd>']
    else:
        dl += ['<dt>code</dt><dd>none yet</dd>']
    dl += ["</dl>"]

    chg = (f'<h2 id="changes">Changes since the record</h2>'
           + ("".join(entry_html(c, 2, with_part=False)
                      for c in sorted(mine, key=lambda c: c["date"], reverse=True))
              if mine else '<p class="sub">Nothing logged against this paper yet.</p>'))

    body = (f'<p class="sub"><a href="../index.html">&larr; the series</a></p>'
            f'<h1>Part {n} &middot; {html.escape(title_of(p))}</h1>'
            f'<div class="record">{rec}</div>'
            f'{abstract}{app}<h2>Downloads</h2>{"".join(dl)}{chg}')
    return page(shell, css, title=f"Part {n} — {title_of(p)}",
                desc=f"Part {n} of the GHU series: its record, its status, and what has moved "
                     f"since.",
                body=body, depth=2, here="PAPERS", build=build)


# ------------------------------------------------------------------ the build

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--legacy", type=pathlib.Path, default=None,
                    help="working copy of karlesmarin/ghu-explorer, whose URLs are already cited")
    ap.add_argument("--skip-tests", action="store_true",
                    help="build without gating it — do not deploy from such a build")
    a = ap.parse_args(argv)

    build = datetime.datetime.now().strftime("%Y-%m-%d")
    shell = (SITE_SRC / "page.html").read_text(encoding="utf-8")
    css = (SITE_SRC / "site.css").read_text(encoding="utf-8")
    series = json.loads((ROOT / "data" / "series.json").read_text(encoding="utf-8"))
    parts = series["parts"]
    groups = load_groups()
    changes = sorted((read_entry(p) for p in sorted((ROOT / "changes").glob("*.md"))),
                     key=lambda c: (c["date"], c["file"]), reverse=True)

    app_src = ROOT / "app" / "index.html"
    if not app_src.exists():
        sys.exit("FATAL: app/index.html does not exist. Run build/build_app.py first — the site "
                 "must not ship without the instrument it is built around.")

    if OUT.exists():
        shutil.rmtree(OUT)                     # a stale page left behind is a page that lies
    for d in ("app", "papers", "changes", "docs", "editions"):
        (OUT / d).mkdir(parents=True)

    written = []

    # The publishing repository's README follows the same reviewed source as the site.
    shutil.copyfile(SITE_SRC / 'README.md', OUT / 'README.md')
    written.append('README.md')

    # Google requires the original filename and body at the property root.
    # Copy bytes, bypassing the page template and canonical metadata.
    from search_index import VERIFICATION_FILES
    for name in VERIFICATION_FILES:
        source = SITE_SRC / "verification" / name
        expected = ("google-site-verification: " + name).encode("ascii")
        if source.read_bytes().rstrip(b"\r\n") != expected:
            raise ValueError("Invalid Google verification file: " + name)
        shutil.copyfile(source, OUT / name)
        written.append(name)

    def write(rel, text):
        p = OUT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        from search_index import metadata
        text = metadata(rel, text)
        p.write_text(text, encoding="utf-8", newline="\n")
        written.append(rel)

    import user_guides
    user_guides.render_all(ROOT, OUT, write, page, shell, css, build)

    # --- home
    counts = site_counts()
    home = ((SITE_SRC / "home.html").read_text(encoding="utf-8")
            .replace("__ANCHOR_SENTENCE__", anchor_sentence(groups))
            .replace("__SERIES_TABLE__", series_table(parts, changes, 0))
            .replace("__CHANGES_RECENT__", "".join(entry_html(c, 0) for c in changes[:2])))
    for token, word in counts.items():
        home = home.replace(token, word)
    write("index.html", page(shell, css,
                             title="GHU Lab — an instrument for gauge-Higgs unification",
                             desc=f"Interactive GHU research laboratory: model builders, "
                                  f"{counts['__N_SIMULATOR_MODES__']} Simulator modes, "
                                  f"{counts['__N_EXPERIMENTS__']} embedded experiments, neutrino "
                                  f"and thermal diagnostics, and experimental comparisons.",
                             body=home, depth=0, here="", build=build))

    # --- the instrument.  Rebuilt rather than copied, because the site's copy carries one thing
    # the standalone file must not: a link back to the home page.  Everything else is identical,
    # and _test_site.py proves that by normalising the one difference away.
    build_app.build(home=APP_HOME, out_path=OUT / "app" / "index.html")
    written.append("app/index.html")

    # --- the series index and one page per paper
    # SIX-DIMENSIONAL WAS TRUE OF THE FIRST FIVE AND OF NOTHING SINCE.  Parts VI to VIII are SU(7)
    # on T²/Z₂ but Part IX is about orbifold boundary conditions at any rank and either dimension,
    # and the instrument's third family is five-dimensional outright.  The qualifier is dropped
    # rather than corrected: the series is about gauge-Higgs unification.
    idx = (f'<h1>The series</h1><p class="lead">{counts["__N_PARTS_C__"]} parts on '
           f'gauge-Higgs unification, in {counts["__N_RECORDS__"]} records'
           f'{counts["__SPLIT_CLAUSE__"]}. They are independent and are best read in order. '
           f'Each has a page here '
           f'that says what its record is, what has moved since, and which part of the instrument '
           f'it is behind.</p>{series_table(parts, changes, 1)}'
           f'<div class="note">A paper page is <strong>living</strong>; the record it points to is '
           f'<strong>frozen</strong>. That is what a DOI is for, and the banner at the top of each '
           f'page says which of the two you are reading.</div>')
    write("papers/index.html", page(shell, css, title="The series — GHU Lab",
                                    desc=f"{counts['__N_PARTS__'].capitalize()} parts on "
                                         f"gauge-Higgs unification, in "
                                         f"{counts['__N_RECORDS__']} records.",
                                    body=idx, depth=1, here="PAPERS", build=build))
    for p in parts:
        write(f"papers/{SLUG[p['numeral']]}/index.html", paper_page(p, changes, build, shell, css))

    # --- the log
    tbl = "".join(f'<tr><td><strong class="sev-{k}">{k}</strong></td><td>{d}</td>'
                  f'<td>{"<strong>yes</strong>" if r else "no"}</td></tr>'
                  for k, (d, r) in SEVERITIES.items())
    log = (f'<h1>What changed, when, and why</h1>'
           f'<p class="lead">One stream, newest first. Every entry answers three questions, and '
           f'the third &mdash; <em>so what</em> &mdash; is the one that decides whether the frozen '
           f'record has to move.</p>'
           f'<table><thead><tr><th style="width:120px">severity</th><th>what it is</th>'
           f'<th style="width:150px">new frozen version?</th></tr></thead><tbody>{tbl}</tbody>'
           f'</table>'
           f'<p>Git history is the audit trail underneath; this log is the human layer on top. '
           f'They are not the same thing and neither replaces the other.</p>'
           + ("".join(entry_html(c, 1) for c in changes) if changes
              else '<p class="sub">Nothing logged yet.</p>'))
    write("changes/index.html", page(shell, css, title="Changes — GHU Lab",
                                     desc="What changed in the papers and the tool, when, why, "
                                          "and whether the frozen record moves.",
                                     body=log, depth=1, here="CHANGES", build=build))

    # --- docs
    drows = "".join(f'<tr><td><code>{html.escape(k)}</code></td><td class="num">'
                    f'{html.escape(v)}</td><td>{html.escape(u) or "&mdash;"}</td>'
                    f'<td>{html.escape(s)}</td></tr>' for k, v, u, s in load_defaults())
    grows = "".join(f'<tr><td><code>{html.escape(g["id"])}</code></td><td>{html.escape(g["group"])}'
                    f'</td><td>{html.escape(g["orbifold"])}</td>'
                    f'<td>{html.escape(g["source"])}</td>'
                    f'<td>{html.escape(g["anchor"])}</td></tr>' for g in groups)
    cite = "<ul>" + "".join(
        f'<li><strong>Part {p["numeral"]}</strong> &mdash; '
        + (f'<code>doi:{p["doi"]}</code>' if p["doi"]
           else '<span style="color:var(--ink3)">no record yet; do not cite</span>')
        + "</li>" for p in parts) + "</ul>"
    docs = ((SITE_SRC / "docs.html").read_text(encoding="utf-8")
            .replace("__DEFAULTS_TABLE__",
                     '<table><thead><tr><th>key</th><th style="width:110px">default</th>'
                     '<th style="width:60px">units</th><th>what fixes it</th></tr></thead>'
                     f'<tbody>{drows}</tbody></table>')
            .replace("__GROUPS_TABLE__",
                     '<table><thead><tr><th>id</th><th>group</th><th>orbifold</th><th>from</th>'
                     f'<th>opens on</th></tr></thead><tbody>{grows}</tbody></table>')
            .replace("__CITE__", cite))
    write("docs/index.html", page(shell, css, title="Documentation — GHU Lab",
                                  desc="Conventions, glossary, how to reproduce every number "
                                       "without the tool, and how to cite it.",
                                  body=docs, depth=1, here="DOCS", build=build))

    # Ship the reviewed dossier and evidence byte for byte. Explicit paths keep
    # private or unrelated data out of the publication.
    evidence = [ROOT / "docs" / "su7-certification.html"]
    evidence += [ROOT / "data" / name for name in (
        "moment_diagnostics.json", "lhc_higgs_mass_reference.json",
        "thermal_crossvalidation.json", "uncertainty_budget.json")]
    for folder in ("su7_certification", "lhc_reference"):
        evidence.extend(sorted((ROOT / "data" / folder).glob("*.json")))
    evidence.append(ROOT / "data" / "su7_certification" / "lean.log")
    for source in evidence:
        rel = source.relative_to(ROOT).as_posix()
        (OUT / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, OUT / rel)
        written.append(rel)
    write(".gitattributes", "# Preserve downloaded evidence and its SHA-256 chain across platforms.\nproof/** -text\nsrc/** -text\nvideo/quantization/** -text\nvideo/media/2026-10-13-quantization-main/** -text\nlean-toolchain -text\n"
                           "data/** -text whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol\n"
                           "# External records retain their original whitespace and checksums.\n"
                           "data/lhc_reference/** -text -whitespace\n"
                           "# Preserve the verified video revision, including VTT line endings.\n"
                           "video/media/2026-10-08-certification/** -text whitespace=blank-at-eol,space-before-tab,cr-at-eol\n"
                           "video/media/2026-10-10-kkgluon/** -text whitespace=blank-at-eol,space-before-tab,cr-at-eol\n"
                           "video/media/2026-10-10-demos/** -text whitespace=blank-at-eol,space-before-tab,cr-at-eol\n"
                           "video/media/2026-10-12-boundary-research/** -text whitespace=blank-at-eol,space-before-tab,cr-at-eol\n"
                           "video/mathematics/** -text whitespace=cr-at-eol\n"
                           "# Preserve downloadable manual hashes across checkouts.\n"
                           "guide/manual/** -text\n"
                           "guide/manual/*.pdf binary\n"
                           "# Preserve original ownership verification responses.\n"
                           "google*.html -text\n"
                           "# Preserve all versioned media, the reviewed app and certificate bytes.\n"
                           "video/media/** -text whitespace=blank-at-eol,space-before-tab,cr-at-eol\n"
                           "video/neutral/** -text whitespace=blank-at-eol,-blank-at-eof,space-before-tab,cr-at-eol\n"
                           "app/index.html -text\n"
                           "proof/** -text whitespace=blank-at-eol,space-before-tab,cr-at-eol\n"
                           "proof/matched-profiles/verify.py -text whitespace=blank-at-eol,-blank-at-eof,space-before-tab,cr-at-eol\n"
                           "src/modules/matched_profiles*.mjs -text whitespace=blank-at-eol,space-before-tab,cr-at-eol\n")
    with (OUT/'.gitattributes').open('a',encoding='utf-8',newline='\n') as attributes:
        attributes.write('src/modules/z_isolation_reference.mjs -text whitespace=blank-at-eol,space-before-tab,cr-at-eol\n')
        attributes.write('src/modules/w_current_reference.mjs -text whitespace=blank-at-eol,space-before-tab,cr-at-eol\n')

    from proof_catalogue import build as build_proof_catalogue
    written.extend(build_proof_catalogue(ROOT, OUT))
    neutral_media = ROOT / 'media/video/2026-10-28-neutral'
    neutral_manifest = json.loads((neutral_media/'manifest.json').read_text(encoding='utf-8'))
    for row in neutral_manifest['files']:
        assert pathlib.Path(row['path']).name == row['path']
        assert hashlib.sha256((neutral_media/row['path']).read_bytes()).hexdigest() == row['sha256']
    neutral_out = OUT / 'video/neutral'
    shutil.copytree(neutral_media, neutral_out, dirs_exist_ok=True)
    written.extend(p.relative_to(OUT).as_posix() for p in neutral_out.rglob('*') if p.is_file())
    quant_media = ROOT / 'media/video/2026-10-13-quantization'
    quant_out = OUT / 'video/quantization'
    shutil.copytree(quant_media, quant_out, dirs_exist_ok=True)
    written.extend('video/quantization/' + p.name for p in quant_media.iterdir() if p.is_file())

    # --- Requested video manual. Only this page uses adjacent, hash-pinned media.
    import video_guide
    video_body = video_guide.render(ROOT, OUT)
    video_page = page(shell, css, title="Video guide — GHU Lab",
                      desc="Watch the GHU Lab controls, certificates, uncertainty and thermal comparisons in English or Spanish, with subtitles and searchable chapters.",
                      body=video_body, depth=1, here="VIDEO", build=build)
    video_page = video_page.replace("and reaches nothing outside itself.",
                                    "and uses only the video assets shipped alongside it.")
    write('video/index.html', video_page)

    # Mathematical companion in English and Spanish; shared evidence and separate general tutorial.
    math_media = ROOT / 'media' / 'video' / '2026-10-17-mathematics-profiles'
    math_out = OUT / 'video' / 'mathematics'
    shutil.copytree(math_media, math_out, dirs_exist_ok=True)
    for math_page in math_media.glob('*.html'):
        text = math_page.read_text(encoding='utf-8')
        if math_page.name in ('index.html', 'index-es.html'):
            es = math_page.name == 'index-es.html'
            notice = ('Vídeo del 17 de octubre: no incluye el cociente neutro finito añadido el 26 de octubre. '
                      'La demo y el manual actuales sí incluyen el apartado 6.' if es else
                      '17 October film: it does not include the finite neutral quotient added on 26 October. '
                      'The current demo and manual include section 6.')
            label = 'Abrir demo actualizada' if es else 'Open updated demo'
            note = ('<aside style="margin:1em;padding:1em;border:1px solid currentColor" data-neutral-coverage>'
                    + notice + ' <a href="../../app/index.html#s=anomalies&amp;demo=boundaryresearch&amp;lang='
                    + ('es' if es else 'en') + '">' + label + '</a> · <a href="../neutral/' + ('index-es.html' if es else 'index.html') + '">' + ('Suplemento neutro y Z · 28 octubre' if es else 'Neutral and Z supplement · 28 October') + '</a></aside>')
            text, count = re.subn(r'(<body\b[^>]*>)', lambda m: m[0]+note, text, count=1)
            assert count == 1, math_page
        write('video/mathematics/' + math_page.name, text)
    # Keep the original media bytes, including its former closing statement, in an archive.
    # Only relative navigation in the archive's HTML is rebased for its extra path level.
    math_old = ROOT / 'media' / 'video' / '2026-10-12-mathematics'
    math_archive = math_out / '2026-10-12'
    shutil.copytree(math_old, math_archive, dirs_exist_ok=True)
    for archive_page in math_archive.glob('*.html'):
        text = archive_page.read_text(encoding='utf-8')
        text = re.sub(r'(href|src)="(\.\./[^"]*)"', lambda m: m[1]+'="../'+m[2]+'"', text)
        archive_page.write_text(text, encoding='utf-8')
    math_previous = ROOT / 'media/video/2026-10-13-mathematics-quantization'
    previous_out = math_out / '2026-10-13'
    shutil.copytree(math_previous, previous_out, dirs_exist_ok=True)
    for previous_page in previous_out.glob('*.html'):
        text = previous_page.read_text(encoding='utf-8')
        text = re.sub(r'(href|src)="(\.\./[^"]*)"', lambda m: m[1]+'="../'+m[2]+'"', text)
        text = text.replace('href="2026-10-12/', 'href="../2026-10-12/')
        previous_page.write_text(text, encoding='utf-8')
    math_previous = ROOT / 'media/video/2026-10-14-mathematics-hypotheses'
    previous_out = math_out / '2026-10-14'
    shutil.copytree(math_previous, previous_out, dirs_exist_ok=True)
    for previous_page in previous_out.glob('*.html'):
        text = previous_page.read_text(encoding='utf-8')
        text = re.sub(r'(href|src)="(\.\./[^"]*)"', lambda m: m[1]+'="../'+m[2]+'"', text)
        text = text.replace('href="2026-10-12/', 'href="../2026-10-12/').replace('href="2026-10-13/', 'href="../2026-10-13/')
        previous_page.write_text(text, encoding='utf-8')
    # Previously served pages are complete frozen documents, including their
    # transcripts and original media paths. Do not wrap them in a new page shell.
    for revision, date in [('', '2026-10-07'), ('2026-10-08', '2026-10-08'),
                           ('2026-10-08-certification', '2026-10-08-certification'),
                           ('2026-10-10-kkgluon', '2026-10-10-kkgluon'),
                           ('2026-10-10-demos', '2026-10-10-demos'),
                           ('2026-10-12-boundary-research', '2026-10-12-boundary-research'),
                           ('2026-10-13-quantization-main', '2026-10-13-quantization-main'), ('2026-10-14-hypotheses','2026-10-14-hypotheses')]:
        video_guide.copy_media(ROOT, OUT, revision)
        rel = f'video/{date}.html'
        shutil.copyfile(SITE_SRC / f'video-{date}.html', OUT / rel)
        written.append(rel)

    # --- editions: the frozen copies, and the pages the published records already point at
    frozen, carried = [], []
    for p in sorted((ROOT / "editions").glob("*.html")):
        shutil.copyfile(p, OUT / "editions" / p.name)
        written.append(f"editions/{p.name}")
        frozen.append(p.name)
    if a.legacy:
        legacy = a.legacy.resolve()
        # All three go into ONE directory, keeping their file names.  The first attempt scattered
        # them -- the selection page into editions/, the other two at the root -- and broke the
        # relative links they carry to each other, which is a failure invisible until someone
        # clicks.  They are frozen artifacts: the site moves around them, they do not move.
        for src_name, dest in (("index.html", "tools-2026-07/index.html"),
                               ("calculator.html", "tools-2026-07/calculator.html"),
                               ("predictor.html", "tools-2026-07/predictor.html")):
            f = legacy / src_name
            if not f.exists():
                sys.exit(f"FATAL: --legacy given but {f} is not there. These three pages are "
                         f"cited from five published Zenodo records; do not ship a site that "
                         f"drops them silently.")
            (OUT / dest).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, OUT / dest)
            written.append(dest)
            carried.append((src_name, dest))

    # This page used to promise a frozen copy of the instrument PER PUBLISHED PAPER, byte-identical
    # to a copy archived with it.  Ten records later it had cut none, and that is the tell: the
    # promise was wrong, not the execution.  The tool evolves on its own clock and a snapshot per
    # paper costs a permanent bill for a problem the receipts already solve -- what makes a result
    # checkable are the gate scripts and their archived outputs, and those DO travel with every
    # record and, since Part IX-A, inside the arXiv submission itself.  So the page now states the
    # narrower promise this project actually keeps, and which it has kept: a URL that a published
    # record points at does not break.  The machinery for cutting an Edition stays (DESIGN.md D1,
    # `editiongate.py`) -- it is cut when a claim needs the tool to run, not by the calendar.
    ed_tbl = ("".join(f'<tr><td><a href="{n}">{n}</a></td><td>frozen copy of the instrument</td>'
                      f'</tr>' for n in frozen))
    ed_tbl = (f'<h2>Editions cut so far</h2>'
              f'<table><thead><tr><th>file</th><th>what it is</th></tr></thead>'
              f'<tbody>{ed_tbl}</tbody></table>') if frozen else ''
    car = ("".join(f'<li><a href="../{d}">/{d}</a> &mdash; the page previously served as '
                   f'<code>/{s}</code>, carried over byte for byte</li>' for s, d in carried)
           if carried else
           "<li>None carried in this build. Pass <code>--legacy</code> with the working copy of "
           "the published repository's tools-2026-07 directory to bring them in.</li>")
    eds = (f'<h1>Editions</h1>'
           f'<p class="lead">This site is the living instrument, and it is rewritten continuously. '
           f'What is archived with a paper is not the tool but its evidence &mdash; the gate '
           f'scripts and their receipts &mdash; so a published result stays checkable whether or '
           f'not this page still looks the way it did. What this page promises is the narrower '
           f'thing the tool can actually keep: a URL a published record points at does not '
           f'break.</p>'
           '<h2>Current laboratory and verification evidence</h2>'
           '<p>The <a href="../app/index.html">current instrument</a> and '
           '<a href="../docs/su7-certification.html">English certification dossier</a> '
           'include the 8 October certification and uncertainty update. Formal algebra, '
           'interval proofs, numerical comparisons and open physical assumptions retain '
           'their separate scope. This living release does not replace a frozen paper.</p>'
           '<h2>Current user guides · 28 October 2026</h2>'
           '<p><a href="../guide/index.html">English</a> and '
           '<a href="../guide/es/index.html" lang="es">castellano</a> guides cover every '
           'menu section, Simulator mode and embedded experiment. The same catalogues supply '
           'in-app help, the glossary and downloadable manuals. Current guidance does not '
           'rewrite frozen evidence or archived tutorials.</p>'
           '<h2>Between physics and mathematics</h2>'
           '<p>Mathematical companion: <a href="../video/mathematics/index.html" lang="en">English · 46 chapters</a> · '
           '<a href="../video/mathematics/index-es.html" lang="es">Castellano · 46 capítulos</a>. '
           'Each edition has 46 animated chapters, with ordinary proofs, exact checks and scoped Lean certificates, including recalibrated GHU potentials, the measured CMS spectrum, correlations and observed ATLAS/CMS limits.</p>'
           '<h2>Versioned video guides</h2>'
           '<p><a href="../video/neutral/index.html">28 October neutral supplement · English</a> · '
           '<a href="../video/neutral/index-es.html">Castellano</a>: six narrated chapters '
           'cover the finite neutral quotient and continuous isolation of Z, with proof, '
           'exact replay and explicit physical limits. Captions and transcripts included.</p>'
           '<p><a href="../video/quantization/index.html">13 October supplement · English</a> · '
           '<a href="../video/quantization/index-es.html">Castellano</a>: eleven chapters on quantization, '
           'the joint U(2) criterion, conditional parent transfer and the lift audit. '
           '<a href="../proof/index.html">Complete certificates and five Lean sources</a>.</p>'
           '<ul><li><a href="../video/index.html">Current revision · 17 October 2026</a>: '
           '47 chapters and 178 scenes per language, all recaptured on 17 October. Includes certified matched profiles in Boundary research and a practical hypothesis comparison walkthrough with measured CMS data, scoped certificates and exports.</li>'
           '<li><a href="../video/2026-10-13-quantization-main.html">Quantization revision · 13 October 2026</a>: 46 chapters and 165 scenes, preserved with its original media.</li>'
           '<li><a href="../video/2026-10-12-boundary-research.html">Boundary revision · 12 October 2026</a>: 45 chapters and 154 scenes, preserved with its original media.</li>'
           '<li><a href="../video/2026-10-10-demos.html">Demo revision · 10 October 2026</a>: '
           '44 chapters and 145 scenes, preserved with its original media.</li>'
           '<li><a href="../video/2026-10-10-kkgluon.html">KK-gluon revision · 10 October 2026</a>: '
           '44 chapters and 144 scenes, adding the first KK gluon against ATLAS and CMS data, captured '
           'before the 🎬 Demo buttons existed. Preserved with its original media.</li>'
           '<li><a href="../video/2026-10-08-certification.html">Certification revision · '
           '8 October 2026</a>: 43 chapters and 139 scenes, with the certificates, uncertainty '
           'and experimental/thermal comparisons, preserved with its original media.</li>'
           '<li><a href="../video/2026-10-08.html">Earlier 8 October guide</a>: the '
           'formula-correction walkthrough, preserved with its original media.</li>'
           '<li><a href="../video/2026-10-07.html">Original 7 October guide</a>: '
           'the first tutorial, retained as a historical version.</li></ul>'
           '<p>The tutorials use adjacent versioned media; they are not self-contained '
           'HTML editions of the scientific instrument. Each player provides English '
           'and Spanish narration, subtitles, transcripts and downloads.</p>'
           f'<h2>Pages carried over from the earlier tools</h2>'
           f'<p>Five published Zenodo records link to the host these pages were served from. A URL '
           f'in a published record is not ours to break, so they keep working:</p><ul>{car}</ul>'
           f'{ed_tbl}'
           f'<h2>When an edition is cut</h2>'
           f'<p>An <em>edition</em> is one self-contained HTML file, carrying everything it needs '
           f'and loading nothing, so that it still runs in ten years from a disk. The build can '
           f'produce one and <code>build/editiongate.py</code> refuses to ship it if it can reach '
           f'outside itself. What has changed is when one is cut: <strong>not once per '
           f'paper</strong>, but when a claim needs the tool to run in order to be checked. No '
           f'paper of this series has needed that &mdash; every number in each of them regenerates '
           f'from the scripts archived with it, without this site.</p>'
           f'<h2>What changed since the paper you are reading</h2>'
           f'<p>That is the question a frozen copy was meant to answer, and the '
           f'<a href="../changes/index.html">log of changes</a> answers it better: every entry '
           f'says what moved, why, and whether it affects the version of record. The papers are '
           f'frozen; this site says out loud when it is not.</p>')
    write("editions/index.html", page(shell, css, title="Editions — GHU Lab",
                                      desc="Why this instrument is living, which URLs are kept "
                                           "alive, and when a frozen edition is cut.",
                                      body=eds, depth=1, here="EDITIONS", build=build))

    # Only current canonical page candidates belong in the search map. Historical
    # artifacts remain reachable through Editions. Omit lastmod rather than invent
    # modification dates for pages whose content has not changed.
    public_base = "https://karlesmarin.github.io/ghu-explorer/"
    from search_index import current_page
    current_pages = [rel for rel in written if current_page(rel)]
    locations = [public_base + ('' if rel == 'index.html' else rel)
                 for rel in sorted(set(current_pages))]
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + ''.join(f'  <url><loc>{html.escape(url)}</loc></url>\n' for url in locations)
          + '</urlset>\n')

    total = sum((OUT / w).stat().st_size for w in written)
    print(f"built {OUT}  ({len(written)} files, {total / 1024:.1f} kB total)")
    for w in written:
        print(f"  {w:<44} {(OUT / w).stat().st_size / 1024:8.1f} kB")

    if a.skip_tests:
        print("\nchecks skipped by request — do not deploy from this build.")
        return 0
    # The build gates itself, exactly as build_app.py does.  A site that is built but not checked
    # is a site nobody checked, because the checking is the step that gets skipped.
    print()
    worst = 0
    for gate in ["_test_site.py", "_test_guide_site.py", "build/check_links.py", "build/quantization_site.mjs", "build/neutral_site.mjs"]:
        r = subprocess.run(["node" if gate.endswith('.mjs') else sys.executable, gate], cwd=ROOT, capture_output=True, encoding="utf-8", errors="replace")
        tail = [ln for ln in r.stdout.strip().split("\n") if ln.strip()][-1:] or ["(no output)"]
        print(f"  {gate:<24} {tail[0].strip()}")
        if r.returncode:
            print(r.stdout[-2500:] + r.stderr[-2500:])
            print("*** SITE RED — do not deploy ***")
        worst = max(worst, r.returncode)
    return worst


if __name__ == "__main__":
    sys.exit(main())
