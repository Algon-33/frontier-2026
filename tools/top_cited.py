"""List the most-cited physics articles published in a given year, from OpenAlex.

OpenAlex (https://openalex.org) is a free, open index of scholarly works; no key
is needed. Citations favour papers published early in the year, data releases,
and papers that sat on arXiv for a year or two before publication, so the table
also gives citations per month since publication.

Usage:  python tools/top_cited.py [year] [per_subfield]
Writes: top-cited-<year>.md in the repository root.
"""
import datetime
import json
import os
import sys
import urllib.parse
import urllib.request

API = "https://api.openalex.org/works"
# OpenAlex subfields under "Physics and Astronomy" (field 31), plus two neighbours.
SUBFIELDS = {
    "Nuclear and high-energy physics": "subfields/3106",
    "Condensed matter physics": "subfields/3104",
    "Atomic, molecular and optical physics": "subfields/3107",
    "Statistical and nonlinear physics": "subfields/3109",
    "Astronomy and astrophysics": "subfields/3103",
    "Electronic, optical and magnetic materials": "subfields/2504",
    "Multidisciplinary (Nature, Science and similar)": "subfields/1000",
}


def fetch(year, subfield, n):
    params = {
        "filter": f"publication_year:{year},type:article,primary_topic.subfield.id:{subfield}",
        "sort": "cited_by_count:desc",
        "per-page": str(n),
        "select": "display_name,publication_date,cited_by_count,primary_location,doi",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)["results"]


def main():
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    today = datetime.date.today()
    out = [f"# Most-cited physics articles published in {year}", "",
           f"From OpenAlex, retrieved {today.isoformat()}; top {n} per subfield by citation count. "
           "\"Per month\" is citations divided by months since the publication date. "
           "Publication dates are journal dates: many of these papers were on arXiv a year or more earlier.", ""]
    for name, sub in SUBFIELDS.items():
        rows = fetch(year, sub, n)
        out += [f"## {name}", "", "| Cites | Per month | Published | Title | Journal |", "|---|---|---|---|---|"]
        for w in rows:
            d = datetime.date.fromisoformat(w["publication_date"])
            months = max(1.0, (today - d).days / 30.4)
            src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
            title = (w["display_name"] or "").replace("|", "/").replace("\n", " ")
            link = f"[{title}]({w['doi']})" if w.get("doi") else title
            out.append(f"| {w['cited_by_count']} | {w['cited_by_count'] / months:.0f} | {w['publication_date']} | {link} | {src} |")
        out.append("")
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), f"top-cited-{year}.md")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("wrote", path)


if __name__ == "__main__":
    main()
