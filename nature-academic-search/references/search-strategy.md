# Search Strategy Guide

## Query Construction

### From topic to query
1. Extract core concepts from the research question
2. Identify synonyms and alternate spellings for each concept
3. Identify disciplinary keywords (e.g., identification strategy, theoretical framework, dependent variable)
4. Assemble Boolean query: `(concept1 OR synonym1) AND (concept2 OR synonym2)`
5. Add field qualifiers for precision: title, abstract, journal name
6. Test and refine — if >500 results, add filters; if <10, broaden terms

### Query templates by domain

| Domain | Template |
|--------|----------|
| Economics | `("policy" OR "intervention") AND ("outcome" OR "effect") AND ("instrumental variable" OR "difference in differences" OR "regression discontinuity")` |
| Political science | `("voting" OR "governance" OR "institution") AND ("participation" OR "accountability" OR "reform")` |
| Sociology | `("inequality" OR "stratification" OR "social mobility") AND ("education" OR "income" OR "health")` |
| Psychology | `("behavior" OR "cognition" OR "attitude") AND ("experiment" OR "survey" OR "intervention")` |
| Methods | `("method") AND ("application") AND (validation OR comparison)` |

## Source Selection

### Decision tree
```
Topic is social science?
├─ Yes → CrossRef primary, Semantic Scholar secondary
│   ├─ Economics? → also search SSRN for working papers
│   ├─ Need SSCI verification? → check Web of Science / Clarivate MJL
│   └─ Chinese topic? → flag for CNKI/万方 manual check
└─ No → out of scope for this skill
```

### Journal scope awareness
- SSCI journals: verify via Clarivate Master Journal List (`mjl.clarivate.com`)
- CSSCI journals: verify via 南京大学评价中心最新目录
- Chinese journals: CNKI/万方 not indexed in CrossRef for most titles — flag for manual check
- Working papers: SSRN, NBER — check if published version exists before citing

## Deduplication Logic

See [Dedup Engine](dedup-engine.md) for the unified deduplication strategy shared by Workflows 1, 2, and 5a.

## Result Ranking

### Default: relevance
Use the search engine's default relevance ranking.

### Date-weighted
When user requests "recent" or "latest": sort by publication date descending.

### Citation-weighted
When user cares about impact: sort by citation count descending (available via CrossRef or Semantic Scholar).

### Combined scoring
For systematic reviews: `score = relevance * 0.5 + recency * 0.3 + citations * 0.2`
