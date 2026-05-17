# Workflow 5: Reference Management

**Purpose:** Manage and enrich reference collections.

**Uses:** [Dedup Engine](../dedup-engine.md) — for 5a (related papers overlap).

## 5a. Find Related Papers

1. Fetch source paper metadata via `search_crossref` (by DOI).
2. Discover related articles via Semantic Scholar `search_semantic_scholar` (citing/cited-by).
3. Filter by relevance, date, or journal.
4. Verify SSCI/CSSCI index status per [Workflow 3](wf3-ssci-cssci-check.md).
5. Deduplicate against source using [Dedup Engine](../dedup-engine.md).
6. Present with context notes and index level labels.

## 5b. BibTeX Generation

1. DOI → `search_crossref` → format as BibTeX.
2. Batch: process multiple DOIs via `scripts/format-converter.py`.
3. Clean: deduplicate by citation key, sort, validate required fields.
   See [BibTeX Format](../ris-bibtex-format.md#bibtex-format) for field requirements.

## 5c. ID Conversion

1. Accept DOI (up to 50).
2. Use `search_crossref` to resolve and enrich metadata.

## 5d. Citation Formatting

1. Accept DOIs.
2. Use CrossRef content negotiation for APA / Chicago / MLA / BibTeX / RIS output.

## 5e. Full-Text Access

1. Check publisher open-access status via CrossRef metadata.
2. Report: structured text / PDF-as-text / metadata-only.
