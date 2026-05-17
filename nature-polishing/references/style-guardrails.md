# Style Guardrails — Social Science

Use this file for mechanical and stylistic checks after the main rewrite.
This file should refine prose and correctness, not override the main writing
strategy in `SKILL.md`.

## Causal language audit

The single most important style check in social-science writing.

### Audit procedure

1. Identify the paper's identification strategy (RCT, IV, DID, RDD, matching, descriptive).
2. Scan every sentence for causal verbs: `cause`, `effect`, `impact`, `lead to`, `increase`, `decrease`, `determine`.
3. For each causal verb, verify that the identification supports that level of claim.
4. Flag and downgrade any causal language that exceeds the identification.

### Causal verb hierarchy

| Verb | Requires |
|------|----------|
| `causes`, `the effect of` | Experimental or strong quasi-experimental identification |
| `leads to`, `results in` | Quasi-experimental with discussed threats |
| `is associated with`, `predicts` | Observational with controls |
| `correlates with`, `is related to` | Descriptive |

### Common errors to flag

- Using "effect" in a descriptive paper
- Using "impact" as a verb (often implies causation; prefer "affect" or "is associated with")
- Saying "X significantly impacts Y" (vague — specify statistical or substantive significance)
- Upgrading "association" to "effect" in the Discussion or Conclusion
- Claiming "evidence of causality" without an identification strategy

## Academic style

- Prefer clear, direct prose over ornate academic language
- Avoid contractions
- Avoid rhetorical questions in polished manuscript prose
- Define abbreviations on first use (except universally known: GDP, RCT, OLS)
- Use American spelling for American journals (AER, APSR), British for British journals (EJ, BJPolS)
- Keep abstracts within journal word limits (economics: ~150 words; psychology APA: ~250 words)
- Titles: economics typically ≤ 12 words; political science allows longer; psychology allows descriptive titles

## Author voice

Social-science conventions for author reference:

- Economics: `we` is standard, even for single-authored papers ("We estimate...")
- Psychology: `we` for multi-authored, first person for single-authored
- Sociology: `I/we` are both acceptable; some subfields prefer impersonal
- Political science: `we` is standard for multi-authored papers

Use active voice for the paper's own actions: "We estimate..." not "It was estimated..."
Use passive voice when the agent is irrelevant: "Data were collected from..."

## Numbers, statistics, and reporting

### Economics conventions

- Report coefficients with standard errors in parentheses
- Use stars for significance in tables: ∗ p<0.10, ∗∗ p<0.05, ∗∗∗ p<0.01
- In text, prefer confidence intervals or precise p-values over stars
- Report effect sizes in interpretable units: "a one-standard-deviation increase in X is associated with a Z% increase in Y"
- Always report N, R², and the set of fixed effects / controls
- Use proper statistical notation: β, SE, CI, p

### Psychology conventions (APA 7th edition)

- Report exact p-values (e.g., p = .032), not inequalities (p < .05)
- Always report effect sizes: Cohen's d, η², r, odds ratios
- Report 95% confidence intervals
- Use the format: F(df1, df2) = X.XX, p = .XXX, η² = .XX
- Leading zero: no leading zero for statistics bounded by 1 (p, r, η²)
- Numbers: use numerals for 10 and above, words for numbers below 10

### General rules

- Use numerals for measurements and statistical results
- Leave a space between value and unit: `25 cm`, `3.2 s`
- Use en dashes for ranges: `2010–2020`
- Keep decimal places consistent within a table or paragraph

## Identification terminology

Correct terminology for common social-science methods:

| Method | Correct term | Avoid |
|--------|-------------|-------|
| Instrumental variables | IV, 2SLS, instrumental variable | "proxy variable" (different concept) |
| Difference-in-differences | DID, difference-in-differences | "before-after comparison" (too vague) |
| Regression discontinuity | RDD, regression discontinuity design | "threshold analysis" |
| Propensity score matching | PSM, matching | "pairing" |
| Fixed effects | FE, fixed effects | "controlling for entity" |
| Random assignment | RCT, randomized controlled trial | "random study" |
| Selection on observables | conditional independence, unconfoundedness | "no omitted variables" |
| Local average treatment effect | LATE | "average effect" (different for IV) |

## Chinese-to-English social-science terminology

| Chinese | English | Notes |
|---------|---------|-------|
| 工具变量 | instrumental variable | Not "tool variable" |
| 双重差分 | difference-in-differences (DID) | Not "double difference" |
| 断点回归 | regression discontinuity design (RDD) | Not "breakpoint regression" |
| 倾向得分匹配 | propensity score matching (PSM) | |
| 固定效应 | fixed effects | |
| 面板数据 | panel data | Not "panel material" |
| 内生性 | endogeneity | |
| 因果识别 | causal identification | Not "causal recognition" |
| 处理效应 | treatment effect | Not "processing effect" |
| 安慰剂检验 | placebo test / falsification test | Not "comfort test" |
| 稳健性检验 | robustness check | Not "firmness test" |
| 异质性分析 | heterogeneity analysis | |
| 外部有效性 | external validity | |
| 排他性约束 | exclusion restriction | |
| 平行趋势假设 | parallel trends assumption | |
| 社会资本 | social capital | |
| 制度变迁 | institutional change | |
| 路径依赖 | path dependence | |

## Sentence and paragraph checks

- Each sentence should express one main proposition
- Dependent clauses must stay attached to a main clause
- Do not join two independent clauses with only a comma (comma splice)
- Each paragraph needs a controlling idea and supporting material
- The first sentence of a paragraph should usually state the point
- Avoid common structure errors such as sentence fragments introduced by `although` or `whereas`
- Keep sentences ≤ 30 words; check any sentence > 20 words for multiple propositions

## Overclaim checklist (social science specific)

Flag and soften:

| ❌ Overclaim | ✅ Replacement |
|-------------|---------------|
| `prove` | `provide evidence that`, `show` |
| `conclusively` | `our results suggest` |
| `unprecedented` | `to our knowledge, among the first` |
| `the first study` | `to our knowledge, this is among the first` |
| `impact` (as verb, implying causation) | `affect`, `is associated with` |
| `significant` (ambiguous) | `statistically significant` or `substantively important` |
| `dramatic increase` | `a [X%] increase` |
| `clearly shows` | `the evidence indicates` |

## Citation format

Social sciences use **author-year format**:

- In-text: `Smith (2020)` or `(Smith 2020; Jones 2021)`
- Multiple authors: `Smith and Jones (2020)` or `Smith et al. (2020)` for 3+
- Economics/political science: no comma before year: `(Smith 2020)`
- Psychology APA: comma before year: `(Smith, 2020)`

## Integrity rules

- Do not invent references
- Do not alter quantitative values unless correcting an obvious typo
- Do not upgrade association to causation
- Do not imply broader generalisability than the design supports
- Do not fabricate identification strategies or theoretical arguments
- Do not claim external validity without evidence

## AI boundary

Use AI for language control, not for scientific fabrication.

Allowed:
- Grammar, clarity, and concision
- Restructuring sections to match discipline conventions
- Hedging and causal-language calibration
- Translation with terminology checking
- Formatting statistics to journal standards

Not allowed:
- Fabricated citations, datasets, or empirical results
- Invented identification strategies or theoretical arguments
- Unsupported causal claims
- Fabricated effect sizes or p-values
