# Writing Strategy — Social Science

Use this file when the user is not just asking for cleaner English, but for better
social-science writing logic. This governs all paragraph- and section-level rewriting.

## Core stance

Academic polishing is not only about style. It is also about making the argument legible,
the causal claims defensible, and the contribution clear. A polished paragraph that
performs the wrong rhetorical job or uses causal language unsupported by the identification
is a failed edit.

## Discipline determines structure

The most common mistake in social-science writing is using the wrong structure for the
discipline. Identify the discipline FIRST, then apply the correct template.

### Economics

```
Introduction (long: 5-10 pages, previews everything)
[Institutional Background / Context]
[Model / Theoretical Framework]
Data
Empirical Strategy / Identification
Results (main → heterogeneity → mechanisms)
Robustness / Falsification
Conclusion (short: 1-2 pages)
```

Key: No separate literature review. Introduction previews results. Conclusion is minimal.

### Political Science

```
Introduction
Theory / Argument (with explicit hypotheses H1, H2, ...)
Research Design
  ├── Data
  ├── Measurement
  └── Estimation
Results / Analysis
[Discussion]
Conclusion
```

Key: Theory section derives testable hypotheses. Alternative explanations must be addressed.

### Psychology

```
Introduction (with hypotheses)
Method
  ├── Participants
  ├── Materials / Measures
  ├── Procedure
  └── Design / Analysis Plan
Results
  ├── Manipulation checks
  ├── Confirmatory analyses
  └── Exploratory analyses (clearly labeled)
Discussion
```

Key: APA format. Pre-registration noted. Effect sizes mandatory. Confirmatory ≠ exploratory.

### Sociology

```
Introduction
Literature Review / Theoretical Framework
Data and Methods
Results / Findings
Discussion
Conclusion
```

Key: Substantial literature review as a separate section. Theoretical positioning is central.

## The Cochrane Introduction (economics)

This is the most distinctive convention in social-science writing. Every sentence in an
economics introduction should serve one of these functions:

1. **Motivate** the question (policy relevance, theoretical puzzle, empirical anomaly)
2. **State** what the paper does ("In this paper, we...")
3. **Preview** a finding with numbers
4. **Describe** the identification strategy
5. **Position** relative to specific existing papers

Anything else is bloat. If a paragraph does not serve one of these functions, cut it or
move it to a footnote.

### Common failures in economics introductions

- Starting with vague importance claims without a specific question
- Deferring the main result to the Results section (readers expect to know the answer early)
- Writing a literature review instead of a contribution statement
- Describing the identification vaguely ("We use an IV approach" without saying what the instrument is)
- Ending the Introduction without a roadmap paragraph

## Causal language as architectural principle

Causal language is not just a style choice — it structures the entire paper. The
identification strategy determines what language is permissible, which in turn shapes
how every section is written.

### Hierarchy

| Design | Permissible language | Paper structure |
|--------|---------------------|----------------|
| RCT | "X causes Y", "the effect of X" | Can have short identification section |
| Quasi-experiment (IV, DID, RDD) | "X causes Y" with caveats | Needs detailed identification + robustness |
| Selection on observables | "X is associated with Y" | Needs careful limitation discussion |
| Descriptive | "X correlates with Y" | Cannot claim mechanisms without separate analysis |
| Qualitative | "the evidence suggests" | Interpretation section replaces causal language |

### Practical editing rule

When polishing, read every sentence that contains a causal verb (`cause`, `effect`,
`impact`, `lead to`, `increase`, `decrease`, `determine`) and check:

1. Does the identification strategy support this claim?
2. If not, downgrade the language.
3. If yes, make sure the identifying assumption is stated somewhere nearby.

## Claim, evidence, boundary

Every important statement in social-science writing should have three parts:

1. `claim`: what is being said
2. `evidence`: what supports it (citation, coefficient, test result)
3. `boundary`: where the claim stops (identification limitation, external validity, measurement concern)

Typical failures:

- Claim without evidence (assertion)
- Evidence without an explicit point (data dump)
- Implication without a scope condition (overclaim)
- Association rewritten as causation (most dangerous)

When polishing, repair these failures before polishing rhythm.

## Contribution as positioning

In social science, contribution is about **positioning relative to specific papers**,
not about filling a vague "gap in the literature."

### Strong contribution statements

- "Unlike Smith (2020), who uses cross-sectional variation, we exploit a policy change that allows..."
- "We extend the work of Jones (2019) to a new context and find that..."
- "Our paper complements the experimental evidence in Lee (2021) with quasi-experimental evidence from..."
- "Relative to the existing literature, our contribution is threefold: (1)..., (2)..., (3)..."

### Weak contribution statements (avoid)

- "We fill a gap in the literature."
- "This topic has received insufficient attention."
- "No study has examined this." (vague — examined what aspect, with what data/design?)

## Writing order is not reading order

Different disciplines have different optimal drafting sequences:

### Economics

1. Tables and figures
2. Results section
3. Identification section
4. Data section
5. Introduction (written last, after results are known)
6. Conclusion
7. Abstract

### Psychology

1. Method
2. Results
3. Introduction
4. Discussion
5. Abstract
6. Title

### General principle

Organize around evidence and argumentative function, not around the chronology
of the raw draft.

## Section-level diagnostic

Before rewriting any section, ask:

| Question | If the answer is no |
|----------|-------------------|
| Is the discipline structure correct? | Restructure before polishing |
| Is the causal language calibrated to the identification? | Downgrade language before polishing |
| Is the contribution clearly stated and positioned? | Rewrite the contribution paragraph |
| Is the identification strategy clearly explained? | Add or expand the identification section |
| Are Results and Discussion properly separated? | Split or merge per discipline convention |
| Is the Conclusion appropriately short? | Cut repetition |
| Does the Abstract preview the key finding with a number? | Revise the abstract |

Priority order for editing:

`discipline structure → causal language → contribution → identification → section logic → paragraph logic → sentence polish`

## Fairness to earlier work

Do not manufacture novelty by flattening previous studies into a weak baseline.

Good:
- `Although Smith (2020) provides compelling experimental evidence, their design does not speak to the extensive margin, which is the focus of our paper.`

Bad:
- `Previous studies have failed to adequately address this question.`

This preserves intellectual honesty while still making the contribution explicit.

## External validity and generalisability

Social-science papers must be honest about the limits of their evidence:

- State the population to which the estimates apply
- Discuss whether the results would hold in other contexts
- For LATE estimates, acknowledge that the effect is local to compliers
- For lab experiments, discuss field validity
- For case studies, discuss generalisability to other cases

## Handling null results

Null results are publishable and should not be buried:

- "We find no statistically significant effect of X on Y."
- "The point estimate is small and statistically indistinguishable from zero."
- "The 95% confidence interval includes both substantively meaningful positive and negative effects, so we cannot draw a firm conclusion."

Do not:
- Present null results as "trending toward significance"
- Selectively report only significant subgroups without adjusting for multiple testing
- Spin null results as support for the hypothesis
