#!/usr/bin/env python3
"""Fetch publications into _data/publications.json.

The list of works comes from ORCID (the source of truth); metadata and citation
counts come from OpenAlex, looked up by DOI. OpenAlex doesn't always link every
author slot to an ORCID, so searching it by ORCID alone can miss papers.

Runs at every site build. If either API is unreachable the existing file is left
untouched, so the site still builds with the last known data.
"""
import json
import sys
import urllib.request
from pathlib import Path

ORCID = "0000-0003-4710-4694"
SURNAME = "Rowe"  # fallback for spotting me in author lists OpenAlex hasn't linked to my ORCID
MAILTO = "jr774@cantab.ac.uk"
OUT = Path(__file__).resolve().parent.parent / "_data" / "publications.json"


def get_json(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def orcid_dois():
    data = get_json(
        f"https://pub.orcid.org/v3.0/{ORCID}/works",
        {"Accept": "application/json"},
    )
    dois = []
    for group in data["group"]:
        for ext in group["external-ids"]["external-id"]:
            if ext["external-id-type"] == "doi":
                dois.append(ext["external-id-value"].lower())
                break
    return dois


def openalex_works(dois):
    url = (
        "https://api.openalex.org/works"
        f"?filter=doi:{'|'.join(dois)}&per_page=200"
        "&select=doi,title,publication_year,publication_date,type,cited_by_count,primary_location,authorships"
        f"&mailto={MAILTO}"
    )
    return get_json(url)["results"]


def is_me(authorship):
    author = authorship["author"]
    if author.get("orcid"):
        return author["orcid"].endswith(ORCID)
    return author["display_name"].split()[-1] == SURNAME


def simplify(work):
    source = (work.get("primary_location") or {}).get("source") or {}
    return {
        "title": work["title"],
        "authors": [
            {"name": a["author"]["display_name"], "me": is_me(a)}
            for a in work["authorships"]
        ],
        "venue": source.get("display_name"),
        "year": work["publication_year"],
        "date": work["publication_date"],
        "type": work["type"],
        "doi": work["doi"],
        "citations": work["cited_by_count"],
    }


def main():
    try:
        dois = orcid_dois()
        works = openalex_works(dois)
    except Exception as err:  # keep the last good data rather than fail the build
        print(f"Publication fetch failed, keeping existing data: {err}", file=sys.stderr)
        return
    found = {w["doi"].removeprefix("https://doi.org/").lower() for w in works}
    for doi in set(dois) - found:
        print(f"Warning: {doi} is on ORCID but not in OpenAlex", file=sys.stderr)
    pubs = sorted((simplify(w) for w in works), key=lambda p: p["date"] or "", reverse=True)
    OUT.write_text(json.dumps(pubs, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {len(pubs)} publications to {OUT}")


if __name__ == "__main__":
    main()
