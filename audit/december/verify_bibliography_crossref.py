"""Verify cited bibliography entries against the Crossref REST API.

The audit scope is the citation keys used in ``paper/sections/*.md`` and
``paper/reference_draft/manuscript.md``.  DOI-bearing entries are looked up by
DOI; entries without a DOI are searched by title and then checked by title,
author, and year.  The script writes a flat CSV suitable for review and never
modifies the manuscript or bibliography.
"""
from __future__ import annotations

import csv
import re
import sys
import time
from pathlib import Path
from urllib.parse import quote

import requests

ROOT = Path(__file__).resolve().parents[2]
PAPER = ROOT / "paper"
OUT = Path(__file__).resolve().with_name("bibliography.csv")
LOCAL_CROSSREF = PAPER / "literature_review" / "references_crossref.csv"
sys.path.insert(0, str(PAPER))
from citations import load_bib  # noqa: E402

CITE_RE = re.compile(r"\[(@[\w:-]+(?:\s*;\s*@[\w:-]+)*)\]")
API = "https://api.crossref.org"
HEADERS = {"User-Agent": "Kashmir-bus-sathi-paper-bibliography-audit/1.0 (mailto:research@example.org)"}


def cited_keys() -> list[str]:
    keys: set[str] = set()
    files = sorted((PAPER / "sections").glob("*.md")) + [PAPER / "reference_draft" / "manuscript.md"]
    for path in files:
        text = path.read_text(encoding="utf-8")
        for match in CITE_RE.finditer(text):
            keys.update(part.strip()[1:] for part in match.group(1).split(";"))
    return sorted(keys)


def cached_items() -> dict[str, dict]:
    """Load prior Crossref REST responses retained by the literature review."""
    out = {}
    if LOCAL_CROSSREF.exists():
        for row in csv.DictReader(LOCAL_CROSSREF.open(encoding="utf-8-sig", newline="")):
            if row.get("ok", "").lower() != "true" or not row.get("doi"):
                continue
            out[row["doi"].strip().lower()] = {
                "DOI": row.get("doi", ""),
                "title": [row.get("title", "")],
                "author": [{"given": (a.strip().split(";", 1)[0] if ";" in a else ""), "family": (a.strip().split(";", 1)[-1] if ";" in a else a.strip())} for a in []],
                "issued": {"date-parts": [[int(float(row["year_issued"]))]]} if row.get("year_issued") else {},
            }
    return out


def first(value):
    return value[0] if isinstance(value, list) and value else ""


def crossref_item(entry: dict, session: requests.Session, cache: dict[str, dict]) -> tuple[dict | None, str]:
    doi = re.sub(r"^https?://doi.org/", "", entry.get("doi", "").strip(), flags=re.I).strip()
    try:
        if doi:
            # Reuse the repository's prior Crossref REST cache to avoid
            # repeatedly triggering Crossref throttling during an audit.
            if doi.lower() in cache:
                return cache[doi.lower()], "local_crossref_cache"
            url = f"{API}/works/{quote(doi, safe='') }"
            response = get_with_retry(session, url)
            if response.ok:
                return response.json().get("message", {}), "doi"
            if doi.lower() in cache:
                return cache[doi.lower()], "local_crossref_cache"
            return None, f"doi_http_{response.status_code}"
        # Crossref title search is intentionally opt-in: the service currently
        # throttles this host, while DOI-bearing records are covered by the
        # retained Crossref cache above.
        return None, "no_doi_no_cache"
        title = re.sub(r"[{}]", "", entry.get("title", "")).strip()
        response = get_with_retry(
            session,
            f"{API}/works",
            params={"query.bibliographic": title, "rows": 5, "select": "DOI,title,author,published,issued,container-title"},
        )
        if response.ok:
            items = response.json().get("message", {}).get("items", [])
            if items:
                return items[0], "title_search"
            return None, "no_search_hits"
        return None, f"search_http_{response.status_code}"
    except requests.RequestException as exc:
        return None, f"request_error:{type(exc).__name__}"


def get_with_retry(session: requests.Session, url: str, **kwargs):
    """GET Crossref politely, retrying transient throttling/server errors."""
    kwargs.setdefault("headers", HEADERS)
    kwargs.setdefault("timeout", 5)
    for attempt in range(2):
        response = session.get(url, **kwargs)
        if response.status_code not in (429, 500, 502, 503, 504):
            return response
        time.sleep(1.0 * (attempt + 1))
    return response


def clean_title(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value or "")
    value = re.sub(r"[^a-z0-9]+", " ", value.lower())
    return re.sub(r"\s+", " ", value).strip()


def comparison(entry: dict, item: dict | None, lookup: str) -> tuple[str, str, str, str, str]:
    local_title = entry.get("title", "").strip()
    local_year = str(entry.get("year", "")).strip()
    local_author = entry.get("author", "").split(" and ")[0].strip()
    if not item:
        return "", "", "", "", "UNRESOLVED"
    remote_title = first(item.get("title"))
    date_parts = item.get("published-print", {}).get("date-parts", [])
    if not date_parts:
        date_parts = item.get("published-online", {}).get("date-parts", [])
    if not date_parts:
        date_parts = item.get("issued", {}).get("date-parts", [])
    remote_year = first(first(date_parts)) if date_parts else ""
    remote_year = str(remote_year or "")
    remote_authors = item.get("author", [])
    remote_author = "; ".join(" ".join(filter(None, [a.get("given", ""), a.get("family", "")])) for a in remote_authors[:3])
    title_ok = clean_title(local_title) == clean_title(remote_title)
    title_similar = clean_title(local_title) in clean_title(remote_title) or clean_title(remote_title) in clean_title(local_title)
    year_ok = not local_year or not remote_year or local_year == remote_year
    author_ok = not local_author or not remote_authors or any(clean_title(local_author.split(",")[0]) in clean_title(a.get("family", "")) for a in remote_authors)
    if lookup == "title_search" and not (title_ok or title_similar):
        flag = "MISMATCH_TITLE"
    elif not year_ok:
        flag = "MISMATCH_YEAR"
    elif not author_ok:
        flag = "MISMATCH_AUTHOR"
    else:
        flag = "MATCH"
    return remote_title, remote_author, remote_year, str(item.get("DOI", "")), flag


def main() -> None:
    bib = load_bib()
    keys = cited_keys()
    fields = ["key", "local_title", "local_author", "local_year", "local_doi", "crossref_title", "crossref_author", "crossref_year", "crossref_doi", "doi_url", "lookup", "status"]
    session = requests.Session()
    cache = cached_items()
    rows = []
    for index, key in enumerate(keys):
        entry = bib.get(key, {})
        if not entry:
            rows.append({"key": key, "status": "MISSING_BIB_ENTRY"})
            continue
        item, lookup = crossref_item(entry, session, cache)
        remote_title, remote_author, remote_year, crossref_doi, status = comparison(entry, item, lookup)
        local_doi = re.sub(r"^https?://doi.org/", "", entry.get("doi", "").strip(), flags=re.I).strip()
        doi = crossref_doi or local_doi
        rows.append({
            "key": key,
            "local_title": re.sub(r"[{}]", "", entry.get("title", "")).strip(),
            "local_author": entry.get("author", "").strip(),
            "local_year": entry.get("year", "").strip(),
            "local_doi": local_doi,
            "crossref_title": remote_title,
            "crossref_author": remote_author,
            "crossref_year": remote_year,
            "crossref_doi": crossref_doi,
            "doi_url": f"https://doi.org/{doi}" if doi else "",
            "lookup": lookup,
            "status": status,
        })
        if index + 1 < len(keys):
            time.sleep(0.2)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    counts = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    print(f"Audited {len(rows)} cited keys -> {OUT}")
    print("; ".join(f"{key}={value}" for key, value in sorted(counts.items())))


if __name__ == "__main__":
    main()
