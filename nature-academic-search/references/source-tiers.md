# Source Tiers & Reliability

Every academic data source is classified by reliability tier to guide automated fallback routing
for social-science literature search. Only social-science-relevant sources are included.

## Tier Definitions

| Tier | Label | API Quality | Fallback Behavior |
|------|-------|-------------|-------------------|
| **T1** | API-backed, structured | Official REST/XML API, stable schema | Use first. If fails → next T1 source. |
| **T2** | API-backed, limited | Official API but narrow coverage or low rate limits | Use when T1 exhausted or insufficient. |
| **T3** | Scraped or manual | Web scraping or no programmatic access | Last resort. Always warn user: "results may be incomplete or stale". |

## Source Classification

### T1 — API-backed, Structured

| Source | API | Rate Limit | Notes |
|--------|-----|------------|-------|
| CrossRef | REST API (JSON) | 50 req/s (no key needed) | Cross-disciplinary; primary for DOI lookup, journal metadata, citation counts |
| Semantic Scholar | REST API (JSON) | 1 req/s (100 with API key) | Supports `fieldsOfStudy=Economics,Political Science,Sociology,Psychology`; citation graph |
| SSRN | REST-like search | Moderate | Social science & economics preprints; fetch via CrossRef DOI or direct |

### T2 — API-backed, Limited

| Source | API | Rate Limit | Notes |
|--------|-----|------------|-------|
| Web of Science | Institutional API | Varies | SSCI/A&HCI verification; requires institutional subscription |
| Scopus | Institutional API | Varies | Scopus Q1/Q2 verification; requires institutional subscription |
| arXiv | OAI-PMH Atom XML | 1 req/3s | Economics preprints (econ.* sections); not for other social science |
| EconStor | OAI-PMH | Moderate | European economics working papers |

### T3 — Scraped or Manual Access

| Source | Method | Risk / Notes |
|--------|--------|-------------|
| Google Scholar | HTML scrape | CAPTCHA blocks, IP bans; use only as last resort |
| JSTOR | No public API | Paywall; use CrossRef DOI for metadata only |
| CNKI / 知网 | No programmatic access | Chinese literature; manual download required; institutional access needed |
| 万方数据 | No programmatic access | Chinese literature; manual download required |
| 南京大学 CSSCI 目录 | Manual PDF / web lookup | Authoritative CSSCI source; no API; must be checked manually |
| Clarivate Master Journal List | Web lookup | Authoritative SSCI source; `mjl.clarivate.com`; manual verification |

## Fallback Routing Rules

For every literature search or citation verification:

```
1. SELECT T1 sources matching the social science domain
2. SEARCH all selected T1 sources in parallel
3. If (result found AND relevance > threshold) → ACCEPT
4. If T1 exhausted or insufficient → ESCALATE to T2
5. If T1+T2 exhausted → ESCALATE to T3 + WARN USER
6. If all exhausted → return partial results + suggest query refinement
```

### Domain → Tier Mapping

| Domain | T1 | T2 | T3 (if needed) |
|--------|-----|-----|-----------------|
| Economics | CrossRef + SSRN | Semantic Scholar (`fieldsOfStudy=Economics`) | Google Scholar / JSTOR |
| Political science | CrossRef | Semantic Scholar (`fieldsOfStudy=Political Science`) | Google Scholar |
| Sociology | CrossRef | Semantic Scholar (`fieldsOfStudy=Sociology`) | Google Scholar |
| Psychology / behavioral | CrossRef | Semantic Scholar (`fieldsOfStudy=Psychology`) | Google Scholar |
| Social science preprints | SSRN + arXiv (econ) | EconStor | Google Scholar |
| SSCI index verification | Web of Science (T2) | Clarivate MJL (manual, T3) | — |
| CSSCI index verification | — | — | 南京大学 CSSCI 目录 (manual, T3) |
| Chinese social science | — | — | CNKI / 万方 (manual, T3) |
| Exhaustive review | CrossRef + Semantic Scholar | WoS + Scopus | Google Scholar |
| Citation verification | CrossRef (DOI) | Semantic Scholar | Google Scholar |

## Index Verification Policy

- **Never assert SSCI status** without checking `mjl.clarivate.com` or WoS database.
- **Never assert CSSCI status** without checking 南京大学评价中心公布的最新目录.
- If verification is not possible in the current session, output **「需核验」** and provide the
  authoritative source URL so the user can confirm independently.
- Do not use journal ranking databases (如 SJR, JCR Impact Factor alone) as a proxy for SSCI/CSSCI inclusion.
