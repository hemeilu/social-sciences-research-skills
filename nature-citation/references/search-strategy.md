# Search Strategy

## Turn claims into searchable concepts

Break each sentence into:

- `phenomenon`: what is being claimed
- `entity`: variable, policy, institution, intervention, population, group, index, scale, or concept
- `relationship`: increases, decreases, predicts, causes, associates with, moderates, mediates,
  explains, correlates with, affects, shapes, constrains, facilitates
- `context`: country, region, time period, cohort, policy regime, organizational setting, survey
  wave, dataset, experiment type, or institutional context
- `boundary`: "in OECD countries", "post-reform", "among adolescents", "in rural China",
  "during the Great Recession", "in field experiments", etc.

Create search queries at three levels:

1. `precise`: entity + relationship + outcome + context
2. `synonym`: alternate names and abbreviations
3. `broad`: field context if no direct paper is found

For Chinese claims, translate the social-science concepts, not the sentence literally. Keep
acronyms and standard nomenclature (e.g., DID, IV, RDD, SEM, ANOVA) unchanged.

## Social-science claim parsing

Social science claims follow distinct structures. Recognize and parse these patterns:

### Causal / identification claims

> "X causally increases Y (based on IV / RDD / DID / RCT)"

- `entity`: treatment / policy / variable X
- `relationship`: causal effect, LATE, ITT, reduced-form estimate
- `context`: identification strategy (instrumental variable, regression discontinuity,
  difference-in-differences, randomized experiment)
- Search queries should include the identification strategy: `instrumental variable`,
  `regression discontinuity`, `difference in differences`, `randomized controlled trial`

### Associational / correlational claims

> "X is associated with / predicts Y"

- Prefer papers that explicitly test the association in the relevant population.
- Do NOT upgrade to causal support grade unless the paper uses a credible identification strategy.

### Mechanism / behavioral claims

> "Agents respond to incentives / frames / priming"

- Search for experimental or quasi-experimental evidence, not just theory.
- Include `experiment`, `field experiment`, `survey experiment`, `lab experiment` as context terms.

### Institutional / structural claims

> "Institutions / policies / norms shape outcome Y"

- Search for cross-country, historical, or comparative evidence.
- Include country/region names, time periods, or policy names as context terms.

### Meta-analytic / review claims

> "The literature shows / evidence suggests on average..."

- Prefer citing meta-analyses or systematic reviews as background support.
- Label as `background support` unless the meta-analysis directly covers the specific claim.

## Support grading

Use the smallest support grade that is defensible:

| Grade | Meaning | Good use |
|---|---|---|
| strong support | Directly tests the same core relationship in a similar context using a credible design | Experimental, quasi-experimental, or high-quality observational claims |
| partial support | Supports one component or a narrower setting, or uses a weaker design | Carefully qualified claims |
| background support | Establishes field context or prior observation | Introduction/background sentences |
| contradictory/limiting | Conflicts with or narrows the claim | Discussion, limitations, or avoid citing as support |
| metadata-only candidate | Metadata suggests relevance; abstract/full text not checked | Screening only |

**Social science rule**: Do not grant `strong support` to an observational study when the manuscript
claim implies causality. If the manuscript says "causes" but the only available evidence is
correlational, note this explicitly and downgrade to `partial support` with a warning.

## Evidence note template

```text
Claim: [original claim]
Paper: [first author/year/title/journal/DOI]
Support grade: [grade]
Index level: [SSCI / A&HCI / Scopus Q1 / CSSCI / 北大核心 / 需核验]
Evidence basis: [title/abstract/publisher page/full text]
Reasoning: [why the result supports or does not support the exact claim]
Identification strategy: [OLS/IV/RDD/DID/RCT/SEM/survey experiment/natural experiment/none stated]
Citation wording: [how to phrase the manuscript sentence if using this citation]
```

## Common failure modes

- An observational correlation is cited as causal evidence.
- A study in a high-income country is cited to support a claim about a developing country.
- A lab experiment is cited to support a population-level policy claim.
- A working paper (NBER/SSRN) is cited without checking if a published version exists.
- The paper supports an average effect but the claim is about a specific subgroup.
- A review is used as primary evidence when original research exists.
- The paper is in a related field but tests a different mechanism.
- A non-SSCI journal is assumed to be SSCI because it has a similar name to a SSCI journal.
- A provincial/university-level journal is treated as CSSCI.
- The claim is too broad for a single citation.

## Better search moves

- Add identification strategy: `instrumental variable AND [topic]`, `regression discontinuity AND
  [policy]`, `difference in differences AND [outcome]`.
- Add country or region: `labor market reform Germany`, `voting behavior United States`,
  `rural education China`.
- Add method or model: `SEM`, `panel data`, `multilevel model`, `meta-analysis`, `fixed effects`,
  `propensity score matching`.
- For economics, also try NBER working paper series via CrossRef or direct NBER search.
- Search SSRN for working paper versions when no published match is found in CrossRef.
- For psychology replication concerns, check if the original finding has a registered replication.
- Use `fieldsOfStudy=Economics` or `fieldsOfStudy=Political Science` in Semantic Scholar to
  filter noise from unrelated fields.
- Search the opposite direction if the claim might be overconfident.
- Use recent date limits for fast-moving areas, but remove them if no SSCI paper appears.
