# Section Moves — Social Science

Use this file only after the main section logic and discipline have been decided in `SKILL.md`. This file provides discipline-specific move orders and phrase patterns for social-science papers.

## Introduction — Economics

The economics introduction is the most distinctive section in all of social science. It follows the **Cochrane convention**: a compressed version of the entire paper.

### Move order (economics)

1. **Hook**: Why does this question matter? (policy, theoretical puzzle, empirical anomaly)
2. **This paper**: "In this paper, we estimate / examine / study..."
3. **Preview of findings**: Key results with numbers
4. **Identification preview**: What variation is exploited, why it is credible
5. **Contribution to literature**: Position relative to specific papers
6. **Mechanism/theory preview** (optional)
7. **Roadmap**: "The remainder of this paper is organised as follows..."

### Useful phrase families

- `Understanding X is important because ...`
- `A central question in [field] is whether ...`
- `Despite the policy relevance of X, credible evidence on its effect remains limited.`
- `In this paper, we exploit [variation source] to estimate the causal effect of X on Y.`
- `Our estimates suggest that X increases Y by Z percent / Z percentage points.`
- `We contribute to the literature on X by providing the first quasi-experimental estimates of ...`
- `Our findings are relevant to recent debates about ...`
- `Our identification strategy relies on ...`
- `The remainder of this paper proceeds as follows.`

### Avoid

- Starting with a dictionary definition
- Vague claims about "growing interest"
- Hiding the main result until the Results section
- Literature reviews that summarise without positioning
- Inflated novelty claims before the contribution is defined

## Introduction — Political Science

### Move order

1. **Puzzle or question**: Why is this important for understanding politics, governance, or conflict?
2. **Existing explanations**: What does prior work argue?
3. **Argument preview**: What is the paper's theoretical argument?
4. **Hypotheses preview**: What testable implications follow?
5. **Research design preview**: How will the hypotheses be tested?
6. **Contribution**: What does this paper add?
7. **Findings preview** (brief)

### Useful phrase families

- `A central puzzle in the study of X is why ...`
- `Existing accounts emphasise ... , but cannot explain ...`
- `We argue that ...`
- `This argument generates the testable implication that ...`
- `We test this argument using ...`
- `Our contribution is to ...`

## Introduction — Psychology

### Move order

1. **Phenomenon**: What psychological phenomenon is being studied?
2. **Theoretical background**: What theories predict what?
3. **Gap**: What has not been tested or resolved?
4. **Present research**: What does this study do?
5. **Hypotheses**: What specific predictions are being tested?

### Useful phrase families

- `X is a well-documented phenomenon in [area], yet ...`
- `According to [theory], ...`
- `However, no study has directly tested whether ...`
- `In the present research, we test the hypothesis that ...`
- `We predict that participants in the [condition] will ...`
- `We pre-registered our hypotheses, sample size, and analysis plan at [registry].`

## Introduction — Sociology

### Move order

1. **Social phenomenon**: What is the sociological puzzle?
2. **Significance**: Why does this matter for understanding inequality, institutions, culture, etc.?
3. **Theoretical traditions**: What intellectual debates frame this question?
4. **Contribution**: How does this paper intervene in those debates?
5. **Data and approach preview**

### Useful phrase families

- `[Social phenomenon] has received renewed attention in the context of ...`
- `Scholars in the [tradition] have argued that ...`
- `A tension exists between [perspective A] and [perspective B] regarding ...`
- `This paper contributes to this debate by ...`
- `Drawing on [data source], we show that ...`

## Theory / Argument Section

Specific to political science and sociology. Not standard in economics (where theory
is usually in the Introduction or a separate Model section).

### Move order

1. Define the key concepts
2. State the causal logic or theoretical mechanism
3. Derive testable implications or hypotheses
4. State hypotheses explicitly: **H1**, **H2**, **H3**

### Useful phrase families

- `We define X as ...`
- `The mechanism linking X to Y operates through ...`
- `This logic implies that ...`
- `Hypothesis 1: [Precise, falsifiable statement]`
- `If our argument is correct, we should observe that ...`

## Identification / Empirical Strategy

Central to quantitative social science (economics, quantitative political science).

### Move order

1. State the estimating equation or research design
2. Define the treatment and the comparison
3. Explain the source of identifying variation
4. Discuss threats to identification
5. Address each threat with evidence or argument
6. State the identifying assumption explicitly

### Useful phrase families

- `Our identification strategy exploits ...`
- `We estimate the following specification: ...`
- `The coefficient of interest is β₁, which captures ...`
- `The identifying assumption is that ...`
- `A potential threat to identification is ... We address this by ...`
- `We implement a difference-in-differences design comparing ...`
- `We use [instrument] as an instrument for [endogenous variable]. The exclusion restriction requires that ...`
- `The first stage F-statistic is ..., above the conventional threshold of 10.`

### Avoid

- `We control for potential confounders` (too vague — name them)
- `We use fixed effects` (specify which fixed effects and why)
- `The results are robust` (robust to what, specifically?)

## Data

### Move order

1. Data source and time period
2. Sample construction and exclusion criteria
3. Key variable definitions and measurement
4. Summary statistics
5. Data limitations

### Useful phrase families

- `We use data from the [survey/administrative source], which covers ...`
- `Our sample consists of N = [number] [units] observed over [period].`
- `We measure X using ... , following [citation].`
- `Table 1 reports summary statistics for the main variables.`
- `A limitation of this data is that ...`

## Results

### Move order

1. Orient the reader to the table or figure
2. State the main finding with the point estimate
3. Discuss statistical significance and economic/substantive significance
4. Note heterogeneity
5. Discuss mechanisms (if applicable)

### Useful phrase families

- `Table [N] reports [OLS/IV/DID] estimates of the effect of X on Y.`
- `Column (1) shows the baseline specification without controls. Column (2) adds ...`
- `The point estimate in our preferred specification (column 3) is [β], significant at the [X]% level.`
- `This implies that a one-standard-deviation increase in X is associated with a [Z] percentage-point [increase/decrease] in Y.`
- `The effect is concentrated among [subgroup], as shown in Panel B.`
- `We find no statistically significant effect for [subgroup], suggesting that ...`

### Avoid

- Discussion-length interpretation in the Results section (economics)
- Reporting only p-values without effect sizes
- Saying "significant" without specifying statistical or substantive significance

## Robustness / Falsification

Unique to quantitative social science. Reports alternative specifications, placebo
tests, and sensitivity analyses.

### Move order

1. State what threat or concern the test addresses
2. Describe the alternative specification or test
3. Report the result
4. Interpret what this means for the main finding

### Useful phrase families

- `To assess the robustness of our main results, we ...`
- `A concern is that ... To address this, we ...`
- `Table [N] reports placebo estimates using ...`
- `Our results are robust to [alternative specification].`
- `The coefficient remains stable when we [include/exclude/change] ...`
- `We conduct a falsification test by ... The null result supports our identifying assumption.`

## Discussion

Not always a separate section in economics (often merged into Results).
Standard in psychology and sociology.

### Move order

1. Restate the main finding
2. Interpret within the theoretical framework
3. Compare with prior work
4. Discuss mechanisms
5. State limitations clearly
6. Policy implications (if applicable)
7. Future directions

### Useful phrase families

- `Our findings are consistent with [theory/prior work].`
- `One possible mechanism is ...`
- `Unlike [Author (Year)], who found ..., our results suggest ...`
- `This difference may be attributable to ...`
- `A limitation of our analysis is that ... This means we cannot rule out ...`
- `These findings have implications for [policy/theory].`

## Conclusion

### Move order

1. One-sentence contribution restatement
2. Key finding with the main number
3. Implication (policy or theoretical)
4. Boundary / limitation acknowledgement
5. Forward look (optional, specific)

### Useful phrase families

- `This paper provides evidence that ...`
- `Our estimates suggest that X [increases/decreases] Y by [Z%].`
- `These findings inform the debate about ...`
- `Important caveats remain: ...`
- `Future work could extend this analysis by ...`

### Avoid

- Restating the entire paper
- Introducing new results
- Ending with vague optimism
- Overclaiming policy implications

## Abstract

### Move order

1. Motivation (1 sentence)
2. What this paper does (1 sentence)
3. Data and design (1 sentence)
4. Main findings with numbers (2-3 sentences)
5. Implication (1 sentence)

Economics abstracts: 100–150 words. Psychology (APA): 150–250 words.

### Useful phrase families

- `We study whether ...`
- `Using [data/design], we find that ...`
- `Our estimates imply that ...`
- `These findings suggest that ...`

## Title

Social-science titles are informative and often include the finding:

- Economics: `"The Effect of X on Y: Evidence from Z"` (≤ 12 words typical)
- Political science: `"Theory label: Specific empirical test"`
- Psychology: `"X Increases Y: Evidence from N Studies"`
- Sociology: `"Theoretical concept and empirical pattern in context"`

Avoid:
- `A study of ...`
- Clickbait hooks
- Unverified `first`
- Excessive jargon

## Related files

- [SKILL.md](../SKILL.md) — Main writing strategy and architecture
- [phrasebank-playbook.md](phrasebank-playbook.md) — Hedging, causal language, transitions
- [style-guardrails.md](style-guardrails.md) — Style checks, causal language audit
- [writing-strategy.md](writing-strategy.md) — Paper-level architecture
