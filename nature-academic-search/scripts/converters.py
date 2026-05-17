# -*- coding: utf-8 -*-
"""
Format converters for academic citations.
Supports: CrossRef JSON -> RIS/BibTeX/ENW.

Each converter accepts parsed data and returns a formatted string.
"""

import re


def ris_escape(text):
    """Strip HTML tags and normalize whitespace for safe RIS field output."""
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# ── CrossRef JSON -> RIS ─────────────────────────────────────────

def crossref_to_ris(data):
    """Convert CrossRef API JSON response to RIS format."""
    msg = data.get("message", data)
    lines = ["TY  - JOUR"]

    for author in msg.get("author", []):
        family = author.get("family", "")
        given = author.get("given", "")
        if family:
            lines.append(f"AU  - {ris_escape(family)}, {ris_escape(given)}")

    title = msg.get("title", [])
    if title:
        lines.append(f"TI  - {ris_escape(title[0])}")

    container = msg.get("container-title", [])
    short_container = msg.get("short-container-title", [])
    if container:
        lines.append(f"JO  - {ris_escape(container[0])}")
        lines.append(f"T2  - {ris_escape(container[0])}")
    if short_container:
        lines.append(f"JA  - {ris_escape(short_container[0])}")

    issued = msg.get("issued", {})
    date_parts = issued.get("date-parts", [[None]])[0]
    year = str(date_parts[0]) if date_parts and date_parts[0] else ""
    if year:
        lines.append(f"PY  - {year}")

    volume = msg.get("volume", "")
    issue = msg.get("issue", "")
    if volume:
        lines.append(f"VL  - {volume}")
    if issue:
        lines.append(f"IS  - {issue}")

    page = msg.get("page", "")
    if page and "-" in page:
        sp, ep = page.split("-", 1)
        lines.append(f"SP  - {sp.strip()}")
        lines.append(f"EP  - {ep.strip()}")
    elif page:
        lines.append(f"SP  - {page}")

    doi = msg.get("DOI", "")
    if doi:
        lines.append(f"DO  - {doi}")
        lines.append(f"UR  - https://doi.org/{doi}")

    abstract = msg.get("abstract", "")
    if abstract:
        abstract = re.sub(r"<[^>]+>", "", abstract)
        lines.append(f"N2  - {ris_escape(abstract)[:500]}")

    lines.append("DB  - CrossRef")
    lines.append("ER  - ")
    return "\n".join(lines) + "\n"


# ── CrossRef JSON -> BibTeX ──────────────────────────────────────

def crossref_to_bib(data):
    """Convert CrossRef API JSON response to BibTeX format."""
    msg = data.get("message", data)

    first_author = msg.get("author", [{}])[0].get("family", "unknown") if msg.get("author") else "unknown"
    issued = msg.get("issued", {})
    date_parts = issued.get("date-parts", [[None]])[0]
    year = str(date_parts[0]) if date_parts and date_parts[0] else ""
    citation_key = f"{first_author.lower()}{year}"

    lines = [f"@article{{{citation_key},"]

    authors = []
    for author in msg.get("author", []):
        family = author.get("family", "")
        given = author.get("given", "")
        if family:
            authors.append(f"{family}, {given}")
    if authors:
        lines.append(f"  author  = {{ {' and '.join(authors)} }},")

    title = msg.get("title", [])
    if title:
        lines.append(f"  title   = {{{{{title[0]}}}}},")

    container = msg.get("container-title", [])
    if container:
        lines.append(f"  journal = {{{container[0]}}},")

    if year:
        lines.append(f"  year    = {{{year}}},")

    volume = msg.get("volume", "")
    if volume:
        lines.append(f"  volume  = {{{volume}}},")

    issue = msg.get("issue", "")
    if issue:
        lines.append(f"  number  = {{{issue}}},")

    page = msg.get("page", "")
    if page:
        lines.append(f"  pages   = {{{page.replace('-', '--')}}},")

    doi = msg.get("DOI", "")
    if doi:
        lines.append(f"  doi     = {{{doi}}},")

    abstract = msg.get("abstract", "")
    if abstract:
        abstract = re.sub(r"<[^>]+>", "", abstract)
        lines.append(f"  abstract = {{{abstract}}},")

    lines.append("}")
    return "\n".join(lines) + "\n"


# ── CrossRef JSON -> ENW ──────────────────────────────────────────

def crossref_to_enw(data):
    msg = data.get("message", data)
    lines = ["%0 Journal Article"]

    title = msg.get("title", [])
    if title:
        lines.append(f"%T {ris_escape(title[0])}")

    for author in msg.get("author", []):
        family = author.get("family", "")
        given = author.get("given", "")
        if family:
            lines.append(f"%A {ris_escape(family)}, {ris_escape(given)}")

    container = msg.get("container-title", [])
    if container:
        lines.append(f"%J {ris_escape(container[0])}")

    volume = msg.get("volume", "")
    if volume:
        lines.append(f"%V {volume}")

    issue = msg.get("issue", "")
    if issue:
        lines.append(f"%N {issue}")

    page = msg.get("page", "")
    if page:
        lines.append(f"%P {page}")

    issued = msg.get("issued", {})
    date_parts = issued.get("date-parts", [[None]])[0]
    year = str(date_parts[0]) if date_parts and date_parts[0] else ""
    if year:
        lines.append(f"%D {year}")

    doi = msg.get("DOI", "")
    if doi:
        lines.append(f"%R {doi}")
        lines.append(f"%U https://doi.org/{doi}")

    abstract = msg.get("abstract", "")
    if abstract:
        abstract = re.sub(r"<[^>]+>", "", abstract)
        lines.append(f"%X {ris_escape(abstract)[:500]}")

    return "\n".join(lines) + "\n"


# ── Format dispatch ─────────────────────────────────────────────

def convert_from_crossref(json_data, fmt):
    """Convert CrossRef JSON to RIS, BibTeX, or ENW."""
    if fmt == "ris":
        return crossref_to_ris(json_data)
    elif fmt == "bib":
        return crossref_to_bib(json_data)
    elif fmt == "enw":
        return crossref_to_enw(json_data)
    raise ValueError(f"Unsupported CrossRef format: {fmt}")


def get_extension(fmt):
    return {"ris": ".ris", "bib": ".bib", "enw": ".enw"}.get(fmt, ".ris")
