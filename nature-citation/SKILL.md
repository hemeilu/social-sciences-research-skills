---
name: nature-citation
description: >-
  Add citations to social-science manuscript text by splitting passages into citable segments,
  searching SSCI, A&HCI, Scopus Q1/Q2 journals (English) and CSSCI, 北大中文核心, 人大复印 (Chinese),
  verifying index status, and exporting one reference-manager-ready output by default.
  Use this skill whenever the user asks to add citations, find SSCI/CSSCI journal support,
  create text-to-reference correspondence, "分段引用", "自动给出引用", "SSCI引用", "CSSCI文献",
  "社会科学引用", "经济学文献", "政治学引用", "中文核心", "支撑文献", "补引用", "找引用",
  or export EndNote/RIS/ENW/Zotero RDF.
---

# Social Science Citation

Use this skill to turn social-science manuscript text into a defensible citation export:

- segmented text with citation candidates for each segment
- index-level classification (SSCI / A&HCI / Scopus Q1/Q2 / CSSCI / 北大核心)
- conservative evidence notes explaining whether each candidate truly supports the segment
- a reference-manager import file in `.enw`, `.ris`, or Zotero `.rdf`

## Chinese-user operating mode

When the user writes in Chinese, provides Chinese manuscript text, or asks for Chinese-language
citations ("CSSCI", "北大核心", "人大复印", "中文核心", "国内文献"):

- Accept text in Chinese; search English sources first unless the topic is explicitly China-specific
  or requires Chinese-language scholarship.
- Return segment notes and evidence notes in Chinese by default.
- Preserve the exact source segment and translate it into one or more English search claims for
  English-source searches.
- For Chinese-journal searches, use CNKI / 万方 (manual) or CrossRef where Chinese journals have DOIs.
- Flag support grade clearly: `强支撑`, `部分支撑`, `背景支撑`, `不建议引用为该句支撑`.
- Do not present a paper as supporting the claim merely because its title is related.

## Default scope

Interpret journal scope from the user's wording:

### English journals (priority order)

1. **SSCI**（Social Sciences Citation Index, Web of Science Core Collection）— primary target
2. **A&HCI**（Arts & Humanities Citation Index）— for humanities-adjacent social science
3. **Scopus Q1/Q2**（Scimago Journal Rank）— supplementary when SSCI unavailable

Do not treat any English journal as SSCI merely because it sounds prestigious. SSCI status must be
verified. See [journal-scope.md](references/journal-scope.md) for the discipline-specific whitelist
and [Index Verification Rules](#index-verification-rules) below.

### Chinese journals (priority order)

1. **CSSCI 来源期刊**（南京大学中国社会科学研究评价中心）— primary for Chinese-language citations
2. **CSSCI 扩展版来源期刊**
3. **北大中文核心期刊目录**（北京大学图书馆）
4. **人大复印报刊资料高频转载来源**

Do not treat provincial/university-level journals as core journals. CSSCI status must be verified
against the authoritative directory. See [Index Verification Rules](#index-verification-rules).

### Scope keywords

- `SSCI` / `SSCI期刊`: search SSCI whitelist in [journal-scope.md](references/journal-scope.md)
- `CSSCI` / `CSSCI来源期刊`: search CSSCI Chinese-journal whitelist
- `经济学` / `政治学` / `社会学` / `心理学`: restrict to that discipline's whitelist
- `中英文` / `双语文献`: search both English (SSCI) and Chinese (CSSCI) sources
- `顶刊`: economics (AER/QJE/JPE), political science (APSR/AJPS), sociology (ASR/AJS),
  psychology (Psychological Science/JPSP) — see full list in journal-scope.md
- `出版社专著`: search publisher whitelist; see [journal-scope.md](references/journal-scope.md)

## Index Verification Rules

1. **SSCI**: verify against Clarivate Web of Science Master Journal List (`mjl.clarivate.com`)
   or within the WoS database. Do not assert SSCI status from reputation or impact factor alone.
2. **CSSCI**: verify against 南京大学中国社会科学研究评价中心 or the latest directory published
   by institutional libraries. Do not assert from reputation alone.
3. If status cannot be confirmed: mark **「需核验」** — do not assert inclusion.
4. **No fabrication**: do not invent authors, titles, volume, issue, pages, DOI, publisher, or
   publication year. If metadata is missing, leave the field blank.
5. Do not cite a working paper as a journal article without confirming published version exists.

## Source hierarchy

Use sources in this order:

1. **Structured bibliographic metadata**: CrossRef (DOI lookup), Semantic Scholar (fieldsOfStudy filter).
2. **Index databases**: Web of Science (SSCI/A&HCI), Scopus (Q1/Q2) — for verification and discovery.
3. **Preprint repositories**: SSRN, arXiv (econ sections) — for working papers and preprints.
4. **Secondary databases**: Google Scholar — as discovery aid only, not as sole support basis.
5. **Chinese databases**: CNKI / 万方 — manual access only; no programmatic API available.

For social-science manuscripts, default to **CrossRef** as the primary search source.
Do NOT route through PubMed — it does not index social science journals.

## Long-article strategy

When the input text is longer than roughly 3000 characters (about 10+ segments), switch to a
batched workflow to avoid timeout, context overflow, or incomplete results:

1. **Auto-detect length.** Count segments after segmentation. If there are more than 10 segments,
   switch to batch mode automatically.
2. **Split by section.** Prefer splitting at paragraph double-line breaks or explicit section
   headings (`Introduction`, `Literature Review`, `Methodology`, `Results`, `Discussion`) so
   each batch is a coherent unit.
3. **Process each batch independently.** Run the Python script once per batch using
   `--batch-size` or `--max-segments`, OR split the text externally and call the script once per
   chunk. Each call writes its own intermediate export file.
4. **Merge results at the end.** After all batches finish, combine the intermediate files into one
   final export. Deduplicate by DOI.
5. **Minimize inline analysis.** For long articles, do NOT write detailed support-grade notes for
   every single segment inline. Instead:
   - Write a compact summary table (segment ID → best candidate → support grade → index level).
   - Point the user to the HTML visualization for full browsing.
   - Only elaborate on segments where no candidate was found or evidence is contradictory.

### Quick guide for Claude

| Segments | Strategy |
|---|---|
| 1–10 | Run once, full inline analysis is fine. |
| 11–25 | Use `--batch-size 10`. Write a compact summary table. Point to HTML. |
| 26+ | Split by section. Run script per section with `--batch-size 10`. Compact summary + HTML only. |

## Workflow

### 1. Segment the text

For each input text:

- Split long text into citable segments. Prefer paragraph boundaries first, then sentence boundaries.
- Keep each segment focused on one citable idea when possible.
- Preserve original order and stable segment IDs such as `S001`, `S002`, `S003`.
- Skip obvious non-citable connective sentences unless the user asks to cite every sentence.
- For very long text, process in batches but keep a single final mapping table.
- If the input has more than about 10 segments, prefer batch mode.

Default segmentation rules:

- Use blank lines as paragraph boundaries.
- If a paragraph is longer than about 700 characters or contains multiple claims, split into sentences.
- Merge very short fragments into neighboring text unless they contain a distinct claim.
- Keep section headings as labels, not as citable segments.

### 2. Parse each segment

For each citable segment:

- Extract the core claim in one sentence.
- Identify claim type: `causal-identification`, `association`, `behavioral-experiment`,
  `institutional`, `mechanism`, `method`, `background`, `definition`, or `review-context`.
  - `causal-identification`: uses IV / RDD / DID / RCT or other credible identification strategy
  - `association`: observational correlation or prediction
  - `behavioral-experiment`: lab, field, or survey experiment
  - `institutional`: cross-country, historical, or comparative structural argument
  - See [search-strategy.md](references/search-strategy.md) for full parsing rules.
- Identify entities, intervention/exposure, outcome, population, directionality, and boundary.
- Convert the claim into 2–4 English search queries:
  - one precise query with all key terms
  - one synonym query
  - one broader background query
  - one identification-strategy or methods query if relevant

If the claim is too broad, split it into citable subclaims rather than searching the whole sentence.

### 3. Search candidate papers

Start with `scripts/nature_citation.py` when internet access is available:

```bash
python scripts/nature_citation.py \
  --text "PASTE MANUSCRIPT TEXT HERE" \
  --scope ssci \
  --outdir /tmp/social-citation \
  --format enw \
  --with-artifacts
```

Useful options:

- `--text-file manuscript.txt`: read long text from a file.
- `--claim "CLAIM TEXT"` or `--claim-file claims.txt`: treat each claim as a segment.
- `--doi 10.xxxx/xxxxx` or `--doi-file dois.txt`: export known DOI records after screening.
- `--scope ssci`: all SSCI Social Sciences journals (default).
- `--scope economics`: economics journals only.
- `--scope business`: ABS business & management journals.
- `--scope econ-biz`: economics + business & management combined.
- `--scope polisci`: political science journals.
- `--scope sociology`: sociology journals.
- `--scope psychology`: psychology & behavioral science journals.
- `--scope communication`: communication journals.
- `--scope education`: education journals.
- `--scope criminology`: criminology journals.
- `--scope top`: ABS 4* + discipline flagships only.
- `--from-year 2019 --to-year 2026`: constrain publication dates (default: open).
- `--rows 40`: raise for broad searches; keep top candidates manageable.
- `--per-segment 3`: number of citation candidates to keep per segment.
- `--batch-size 10`: process segments in batches of N.
- `--max-segments 20`: cap segments in one run. Useful for section-by-section workflows.
- `--max-retries 2`: retry transient CrossRef failures before skipping.
- `--format enw|ris|zotero-rdf`: export format.
- `--mailto you@example.com`: use CrossRef's polite pool.
- `--sleep 0.3`: seconds between CrossRef requests (raise to 1.0 if rate-limited).

### 4. Evaluate whether each paper supports the segment

Use a conservative support scale:

- `strong support`: the paper directly tests the same relationship/mechanism/method and the result
  supports the segment using a credible design.
- `partial support`: the paper supports part of the segment, a related model, or a narrower condition.
- `background support`: the paper supports field context, not the specific claim.
- `contradictory/limiting`: the paper conflicts with or narrows the claim.
- `metadata-only candidate`: title/metadata suggest relevance, but abstract/full text not checked.

**Social science rule**: Do not grant `strong support` to an observational study when the
manuscript claim implies causality. If the best available evidence is correlational but the
claim says "causes", downgrade to `partial support` and flag the identification gap explicitly.

Never cite a `metadata-only candidate` without checking the abstract or publisher page.

### 5. Literature review structure

When the user requests a full literature review (文献综述), organize output into ALL of the
following categories. Do not omit any category; if a category has no coverage, state so explicitly:

| Category | Chinese Label | What to Include |
|----------|--------------|----------------|
| Classic theory literature | 经典理论文献 | Foundational papers/books that established the framework; typically pre-2000 |
| Recent research (past 5 years) | 近五年研究 | Papers published 2020–present |
| Domestic research | 国内研究 | Chinese-language or China-based studies; prefer CSSCI sources |
| Foreign research | 国外研究 | Non-Chinese studies; prefer SSCI sources |
| Theoretical research | 理论研究 | Papers that build or extend conceptual/formal models |
| Empirical research | 实证研究 | Papers using data, experiments, or quasi-experiments |
| Controversies and gaps | 争议与不足 | Conflicting findings, methodological debates, unresolved questions |
| Future research directions | 未来研究方向 | Gaps the literature itself identifies; areas needing more work |

### 6. Export reference-manager file

Default behavior:

- write one reference-manager file
- support publication time filters with `--from-year` and `--to-year`
- for long or ambiguous texts, use `--with-artifacts` so the HTML browser is available

Default file:

- `references.enw`: EndNote tagged export

Optional:

- `references.ris`: if the user requests RIS instead of ENW
- `references.rdf`: if the user requests Zotero RDF

Do not invent missing fields. If DOI, pages, volume, or issue are missing, leave them absent rather
than fabricating them.

### 7. Optional review artifacts

Generate review artifacts (HTML/TSV/JSON/report) for long or ambiguous runs:

- Use `--with-artifacts` when the text is long, the query is broad, or the user needs manual curation.
- Report the HTML visualization path prominently in your final answer when artifacts are enabled.
- Generate TSV/JSON/report alongside the HTML so the user has multiple views.

### 8. Report results

Unless the user asks for a different format, return:

```text
交互式引用浏览器
- [absolute path to citation_visualization.html]  ← 在浏览器中打开，可筛选/选择/下载引用

检索范围
- [SSCI / CSSCI / 顶刊 / 出版社白名单, plus date limits]

分段引用对应关系
S001: [source segment]
  - [Author, year, title, journal, DOI]
  - 索引级别: [SSCI / A&HCI / Scopus Q1 / CSSCI / 北大核心 / 需核验]
  - 支撑等级: [strong / partial / background / limiting / metadata-only]
  - 插入建议: [after sentence / after clause]

导出文件
- [absolute path to references.enw / references.ris / references.rdf]

风险和缺口
- [需核验期刊列表, 虚构风险, 无直接 SSCI/CSSCI 文献的段落, 识别策略缺口, etc.]
```

Put the HTML browser path FIRST. If no suitable SSCI/CSSCI paper exists for a segment, say so
plainly and note the best nearby option with its actual index level.

## Search quality rules

- Prefer precision over volume. A useful answer is 3–8 candidates per segment, not 50 loosely related papers.
- Use exact phrase searches only for distinctive terms; otherwise use concept terms and synonyms.
- Verify journal identity against the SSCI/CSSCI whitelist — do not assume from title alone.
- Treat citation count as a tie-breaker, not evidence of support.
- For causal claims, prefer papers with credible identification strategies; downgrade purely
  observational evidence.
- Date-sensitive topics require current searching and explicit search date.
- For a working paper (SSRN/NBER), check if a published journal version exists before citing.

## Related files

| File | Open when |
|---|---|
| [references/search-strategy.md](references/search-strategy.md) | You need help translating a claim into search queries, support grades, or social-science claim types |
| [references/journal-scope.md](references/journal-scope.md) | You need the SSCI/CSSCI journal whitelist, discipline top-journal list, or publisher whitelist |
| [references/ris-endnote.md](references/ris-endnote.md) | You need RIS, EndNote, or Zotero RDF export guidance |
| [scripts/nature_citation.py](scripts/nature_citation.py) | You need to segment text, search CrossRef, export ENW/RIS/RDF, and generate HTML |

## Source notes

This skill uses CrossRef REST API, Semantic Scholar API, and Clarivate Web of Science / NJU CSSCI
as authoritative index sources. Journal scope and index status must be verified at use time because
SSCI/CSSCI coverage changes across review cycles. Do not treat any list in this skill as a
permanent guarantee of SSCI or CSSCI inclusion.
