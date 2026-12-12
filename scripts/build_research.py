#!/usr/bin/env python3
"""Build the reading list (research/README.md) and the knowledge graph page
(research/knowledge_graph.html) from research/data/landscape.json.

Edit only landscape.json, then run:  python3 scripts/build_research.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "research" / "data" / "landscape.json"
TEMPLATE = ROOT / "scripts" / "graph_template.html"
ORDER = {"core": 0, "key": 1, "background": 2}

# Suggested order for the core reads: from the parent paper, through the
# evidence that metric state is in the latents, to the closest prior work.
CORE_ORDER = [
    "skyjepa", "lejepa", "leworldmodel", "pldm", "jepawm_success", "dinowm",
    "vjepa2", "seese3", "pokeworld", "gornet", "jlaw", "latentslam",
    "deepvio", "selective_fusion", "aquajepa", "monotone", "mad", "avoidjepa",
]


def md_escape(s):
    return str(s).replace("|", "\\|")


def link(p):
    return f"[{md_escape(p['t'])}]({p['u']})" if p["u"] else md_escape(p["t"])


def build_readme(d):
    P = {p["id"]: p for p in d["papers"]}
    A = {a["id"]: a for a in d["areas"]}
    out = [
        "# Implicit VIO research landscape",
        "",
        f"_Updated {d['meta']['updated']}._ {d['meta']['about']}",
        "",
        "- Interactive knowledge graph: [knowledge_graph.html](knowledge_graph.html) (open locally in a browser; also published as a claude.ai artifact).",
        "- Data: [data/landscape.json](data/landscape.json). Edit that file, then run `python3 scripts/build_research.py` to rebuild this page and the graph.",
        "",
        "Status: " + "; ".join(f"**{k}**: {v}" for k, v in d["meta"]["status_legend"].items()),
        "",
        "Tier: " + "; ".join(f"**{k}**: {v}" for k, v in d["meta"]["tier_legend"].items()),
        "",
        "## Core reading order",
        "",
    ]
    core = [i for i in CORE_ORDER if i in P] + [
        p["id"] for p in d["papers"] if p["tier"] == "core" and p["id"] not in CORE_ORDER
    ]
    for n, i in enumerate(core, 1):
        p = P[i]
        out.append(f"{n}. {link(p)} ({p['a']}, {p['y']}, {p['v']}). {p['why']}")
    out += ["", "## Open questions the project can own", ""]
    for g in d["gaps"]:
        areas = ", ".join(A[a]["name"] for a in g["areas"])
        out.append(f"- **{g['name']}** ({areas}). {g['note']}")
    out += ["", "## Reading list by area", ""]
    for a in d["areas"]:
        ps = sorted(
            (p for p in d["papers"] if p["ar"][0] == a["id"]),
            key=lambda p: (ORDER[p["tier"]], -p["y"]),
        )
        also = sorted(
            (p for p in d["papers"] if a["id"] in p["ar"][1:]),
            key=lambda p: (ORDER[p["tier"]], -p["y"]),
        )
        out += [f"### {a['name']}", "", a["blurb"], ""]
        out += ["| Paper | Year | Venue | Tier | Status | Why it matters |", "|---|---|---|---|---|---|"]
        for p in ps:
            out.append(
                f"| {link(p)} | {p['y']} | {md_escape(p['v'])} | {p['tier']} | {p['st']} | {md_escape(p['why'])} |"
            )
        if also:
            out += ["", "Also relevant here: " + ", ".join(link(p) for p in also)]
        out.append("")
    return "\n".join(out)


def main():
    d = json.loads(DATA.read_text())
    ids = {p["id"] for p in d["papers"]}
    areas = {a["id"] for a in d["areas"]}
    for p in d["papers"]:
        assert set(p["ar"]) <= areas, p["id"]
        for t, _ in p.get("rel", []):
            assert t in ids, (p["id"], t)
    (ROOT / "research" / "README.md").write_text(build_readme(d))
    data = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.read_text().replace("__DATA__", data)
    (ROOT / "research" / "knowledge_graph.html").write_text(html)
    print(f"Built README and graph: {len(d['papers'])} papers, {len(d['areas'])} areas, {len(d['gaps'])} gaps")


if __name__ == "__main__":
    main()
