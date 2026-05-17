---
name: nature-academic-search
description: >-
  Social-science literature search, citation verification, SSCI/CSSCI index checking,
  citation file management (.ris/.bib/.enw conversion), and reference management via
  MCP tools (CrossRef, Semantic Scholar, Web of Science). Covers English journals (SSCI,
  A&HCI, Scopus Q1/Q2) and Chinese journals (CSSCI, 北大中文核心, 人大复印). Use when the
  user needs coordinated multi-step literature workflows beyond a single MCP call,
  including "文献综述", "SSCI期刊检索", "CSSCI来源期刊", "社科文献", "中文核心".
---

# Social Science Academic Search

Multi-source literature search, citation verification, index-level filtering (SSCI/CSSCI),
and reference management for social-science manuscripts.

## MCP Tools

### Core Search

| Tool | Source | Best For |
|------|--------|----------|
| `search_crossref` | paper-search MCP | DOI lookup, journal metadata, citation counts; primary for English social science |
| `search_semantic_scholar` | paper-search MCP | Citation graph, `fieldsOfStudy` filter for social science disciplines |
| `search_webofscience` | paper-search MCP | SSCI/A&HCI index verification, curated citation reports |

### Extended Search

| Tool | Source | Best For |
|------|--------|----------|
| `search_google_scholar` | paper-search MCP | Broad academic search, working papers (scraped — use as last resort) |
| `search_scopus` | paper-search MCP | Scopus Q1/Q2 verification, cross-disciplinary |
| `search_arxiv` | paper-search MCP | Economics preprints (econ.GN, econ.TH sections) |

### Utilities

| Tool | Purpose |
|------|---------|
| `search_crossref` with DOI | Fetch full bibliographic metadata by DOI |

## Source Routing

See [Source Tiers & Reliability](references/source-tiers.md) for the complete tier classification and fallback rules.

Quick guide:

| User need | Primary (T1) | Secondary (T2) | Last Resort (T3) |
|-----------|-------------|-----------------|-------------------|
| Economics | CrossRef + SSRN | Semantic Scholar (`fieldsOfStudy=Economics`) | Google Scholar / JSTOR |
| Political science | CrossRef | Semantic Scholar (`fieldsOfStudy=Political Science`) | Google Scholar |
| Sociology | CrossRef | Semantic Scholar (`fieldsOfStudy=Sociology`) | Google Scholar |
| Psychology / behavioral | CrossRef | Semantic Scholar (`fieldsOfStudy=Psychology`) | Google Scholar |
| Social science preprints | SSRN + arXiv (econ) | EconStor | Google Scholar |
| SSCI index verification | Web of Science | Clarivate Master Journal List (manual) | Scopus |
| CSSCI index verification | 南京大学 CSSCI 目录 (manual) | 学校图书馆 CSSCI 公告 | 万方 / 知网期刊详情 |
| Chinese social science | CNKI / 万方 (manual) | — | — |
| Exhaustive review | CrossRef + Semantic Scholar | WoS + Scopus | Google Scholar |
| Citation count sensitive | Semantic Scholar | CrossRef | — |

## Index Verification Rules

**SSCI**: A journal's SSCI status must be verified against the **Clarivate Web of Science Master
Journal List** (`mjl.clarivate.com`) or within the Web of Science database. Do not assume SSCI
status from journal reputation or impact factor alone.

**CSSCI**: A journal's CSSCI status must be verified against:
1. 南京大学中国社会科学研究评价中心发布的最新 CSSCI 来源期刊目录
2. 各高校图书馆公告的 CSSCI 当期目录
3. CSSCI 数据库本身

If SSCI or CSSCI status cannot be confirmed from current authoritative sources, mark as **「需核验」**
and do not assert inclusion.

## Workflows

| # | Workflow | Reference |
|---|----------|-----------| 
| 1 | Multi-Source Literature Search | [wf1](references/workflows/wf1-multi-source-search.md) |
| 2 | Citation Verification | [wf2](references/workflows/wf2-citation-verification.md) |
| 3 | SSCI/CSSCI Index Check | [wf3](references/workflows/wf3-ssci-cssci-check.md) |
| 4 | Citation File Management | [wf4](references/workflows/wf4-citation-file-mgmt.md) |
| 5 | Reference Management | [wf5](references/workflows/wf5-reference-mgmt.md) |

## Shared Modules

| Module | Purpose |
|--------|---------|
| [Dedup Engine](references/dedup-engine.md) | Unified deduplication (WFs 1, 2, 5a) |
| [Citation Parser](references/citation-parser.md) | Extract citations from documents (WF 2) |
| [Search Strategy](references/search-strategy.md) | Query construction, source selection, ranking |
| [RIS/BibTeX Format](references/ris-bibtex-format.md) | Format specifications and field mappings |
| [Format Converter](scripts/format-converter.py) | Multi-source .ris/.bib/.enw downloader |

## Environment Setup

### API Keys (optional but recommended)

| Service | Env Var | Register At | Free Tier |
|---------|---------|-------------|-----------|
| Semantic Scholar | `SEMANTIC_SCHOLAR_API_KEY` | [api.semanticscholar.org](https://api.semanticscholar.org/) | 100 req/s with key (1/s without) |

Set via `export` or `.env` file.

### Proxy (if behind firewall)

```bash
export http_proxy=http://127.0.0.1:7890
export https_proxy=http://127.0.0.1:7890
```

### Pre-flight Check

```bash
python scripts/preflight.py
```

Run before batch operations to verify API endpoints are reachable.

### Format Converter Dependencies

The format converter (`scripts/format-converter.py`) uses Python stdlib only — no extra dependencies. Run `python scripts/format-converter.py --test` to verify the conversion pipeline.

## Error Handling

- **MCP tool unavailable**: report specific failure, continue with remaining tools.
- **No results**: broaden terms, try alternative sources, suggest user refine query.
- **Script failure (2x)**: fall back to manual generation from MCP-fetched metadata.
- **SSCI/CSSCI unverifiable**: mark as 「需核验」, do not assert status.

## Limitations

- Google Scholar and Semantic Scholar are scraped (not API-backed) — results may vary.
- Chinese literature (CNKI / 万方) requires institutional access or manual download; no MCP tool available.
- CSSCI cannot be verified programmatically — always refer user to NJU's authoritative list.
- Citation counts may be delayed (CrossRef updates monthly).
