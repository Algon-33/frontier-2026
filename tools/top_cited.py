"""List the most-cited physics articles published in a given year, from OpenAlex.

OpenAlex (https://openalex.org) is a free, open index of scholarly works; no key
is needed. This version filters the raw list:

- junk sources (self-citing repositories, paper-mill journals);
- reviews, roadmaps, compilations and lecture notes;
- old preprints: papers whose arXiv identifier dates from before --since
  (default 2507, i.e. July 2025), since their news is older than the year.

Data releases are kept but marked, because some carry new results.

Usage:  python tools/top_cited.py [year] [keep_per_subfield] [since_YYMM]
Writes: top-cited-<year>.md (table) and tools/top-cited-<year>.json (with abstract openings).
"""
import datetime
import json
import os
import re
import sys
import urllib.parse
import urllib.request

API = "https://api.openalex.org/works"
SUBFIELDS = {
    "Nuclear and high-energy physics": "subfields/3106",
    "Condensed matter physics": "subfields/3104",
    "Atomic, molecular and optical physics": "subfields/3107",
    "Statistical and nonlinear physics": "subfields/3109",
    "Astronomy and astrophysics": "subfields/3103",
    "Electronic, optical and magnetic materials": "subfields/2504",
}
JUNK_SOURCES = re.compile(r"zenodo|IJAIRI|Research Publication and Reviews|preprints\.org|SSRN|Academic and Industrial Research", re.I)
REVIEW_SOURCES = re.compile(r"Reviews of Modern Physics|Physics Reports|Lecture Notes|Community Reports|Living Reviews|Annual Review|Reports on Progress|Special Topics", re.I)
REVIEW_TITLES = re.compile(r"\breview\b|roadmap|\boverview\b|survey|perspective|white paper|\bvision\b|status of|averages of|the science of|tutorial|lecture|community consensus|landscape|prospects", re.I)
DATA_RELEASE = re.compile(r"data release|\bDR\d\b|catalog|GWTC", re.I)
ARXIV = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4})\.\d{4,5}", re.I)


def fetch(year, subfield, n):
    params = {
        "filter": f"publication_year:{year},type:article,primary_topic.subfield.id:{subfield}",
        "sort": "cited_by_count:desc",
        "per-page": str(n),
        "select": "display_name,publication_date,cited_by_count,primary_location,locations,doi,abstract_inverted_index",
    }
    with urllib.request.urlopen(API + "?" + urllib.parse.urlencode(params), timeout=90) as r:
        return json.load(r)["results"]


def abstract(w, limit=420):
    inv = w.get("abstract_inverted_index") or {}
    words = sorted((p, t) for t, ps in inv.items() for p in ps)
    return " ".join(t for _, t in words)[:limit]


def arxiv_yymm(w):
    for loc in w.get("locations") or []:
        for key in ("landing_page_url", "pdf_url"):
            m = ARXIV.search(loc.get(key) or "")
            if m:
                return m.group(1)
    return None


def main():
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    keep = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    since = sys.argv[3] if len(sys.argv) > 3 else "2507"
    today = datetime.date.today()
    md = [f"# Most-cited physics articles published in {year} (filtered)", "",
          f"From OpenAlex, retrieved {today.isoformat()}. Removed: junk sources, reviews and compilations, and papers "
          f"whose arXiv preprint predates {since[:2]}/{since[2:]} (year/month). Kept: up to {keep} per subfield. "
          "\"arXiv\" is the preprint's year and month where one was found; blank means none was found, not that none exists. "
          "Data releases are kept and marked.", "", "**This file is only the raw table.** Context, probability and magnitude guesses for every paper are in `first-pass.md`.", ""]
    dump, seen = {}, set()
    for name, sub in SUBFIELDS.items():
        rows, dropped = [], {"junk": 0, "review": 0, "old preprint": 0}
        for w in fetch(year, sub, 200):
            title = (w["display_name"] or "").replace("|", "/").replace("\n", " ")
            src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
            ax = arxiv_yymm(w)
            if title.lower() in seen:
                continue
            if JUNK_SOURCES.search(src) or not src:
                dropped["junk"] += 1
                continue
            if REVIEW_SOURCES.search(src) or REVIEW_TITLES.search(title):
                dropped["review"] += 1
                continue
            if ax and ax < since:
                dropped["old preprint"] += 1
                continue
            seen.add(title.lower())
            d = datetime.date.fromisoformat(w["publication_date"])
            months = max(1.0, (today - d).days / 30.4)
            rows.append({"cites": w["cited_by_count"], "per_month": round(w["cited_by_count"] / months),
                         "published": w["publication_date"], "arxiv": ax or "", "title": title, "journal": src,
                         "doi": w.get("doi") or "", "data_release": bool(DATA_RELEASE.search(title)),
                         "abstract": abstract(w)})
            if len(rows) >= keep:
                break
        dump[name] = rows
        md += [f"## {name}", "", f"Dropped before reaching {keep}: " + ", ".join(f"{v} {k}" for k, v in dropped.items()) + ".", "",
               "| Cites | Per month | Published | arXiv | Title | Journal |", "|---|---|---|---|---|---|"]
        for r in rows:
            t = f"[{r['title']}]({r['doi']})" if r["doi"] else r["title"]
            md.append(f"| {r['cites']} | {r['per_month']} | {r['published']} | {r['arxiv']} | {t}{' (data release)' if r['data_release'] else ''} | {r['journal']} |")
        md.append("")
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, f"top-cited-{year}.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(md))
    with open(os.path.join(root, "tools", f"top-cited-{year}.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(dump, f, ensure_ascii=False, indent=1)
    print("wrote table and json")


if __name__ == "__main__":
    main()
