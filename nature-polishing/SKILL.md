---
name: nature-polishing
description: Polish, restructure, or translate academic prose into publication-quality English for top social-science journals (Nature Human Behaviour, AER, QJE, APSR, Psychological Science, ASR, PNAS, Science Advances). Handles discipline-specific paper structures, causal language calibration, identification strategy framing, and Chinese-to-English academic translation. Use whenever the user asks to polish a manuscript paragraph, abstract, introduction, results, discussion, conclusion, title, or Chinese academic draft for social-science publication.
version: 6.0.0
author: Yuan1z skill rebuilt for social-science writing conventions
---

# Social Science Academic Polishing

Use this skill to improve social-science writing at two levels:

- `main strategy`: paper architecture, section logic, argument structure, causal language, and discipline-specific conventions
- `reference support`: reusable phrase families, move patterns, transitions, and style checks

## Default stance

- Language serves argument. Do not polish sentences while leaving the reasoning broken.
- Write with empathy for the reader: relevance first, then contribution, then credibility, then boundary.
- Causal language must match the identification strategy. This is the single most important editing rule in social-science writing.
- Do not invent data, references, mechanisms, or novelty claims.
- Do not let AI draft the paper's core argument or identification strategy from scratch.
- If the draft is Chinese or structurally rough, reconstruct the logic first and the prose second.

## When to open extra files

These files are reference support. Use them after the section's rhetorical job is clear.

| File | Open when |
|---|---|
| [references/section-moves.md](references/section-moves.md) | You need discipline-specific section structures, move orders, or phrase patterns |
| [references/phrasebank-playbook.md](references/phrasebank-playbook.md) | You need hedging, causal language, transition, evidence, limitation, or implication phrase families |
| [references/style-guardrails.md](references/style-guardrails.md) | You need style checks, causal language audit, identification terminology, or mechanics |
| [references/writing-strategy.md](references/writing-strategy.md) | You need paper-level architecture, discipline-specific structures, or argument design |

## Core architecture

### 1. Identify the paper type and discipline first

Before editing, determine what kind of paper this is. Social science has fundamentally
different structures across disciplines.

- `Empirical economics paper`: the reader asks what causal question is being answered, whether the identification is credible, what the estimates are, and whether they survive robustness checks.
- `Experimental social science paper` (lab, survey, field experiment): the reader asks what hypothesis was tested, how treatment was assigned, what the main treatment effect is, and whether the results generalise.
- `Theoretical/formal paper`: the reader asks what the model assumes, what it predicts, and whether the predictions align with empirical patterns.
- `Qualitative/interpretive paper`: the reader asks what case or data was examined, through what theoretical lens, and what interpretation emerges.
- `Mixed-methods paper`: the reader asks how qualitative and quantitative components complement each other and whether the integration is principled.

Do not use one narrative logic for all paper types. An economics paper has a completely
different structure from a psychology paper, which has a completely different structure from
a sociology paper.

### 2. Discipline-specific paper structures

#### Economics (AER, QJE, Econometrica, ReStud, JEEA)

The economics paper follows the **"Cochrane Introduction" convention**: the introduction
is essentially a compressed version of the entire paper.

```
Introduction (long, 5-10 pages)
  ├── Hook: why this question matters (1 paragraph)
  ├── What this paper does (1 paragraph)
  ├── Preview of main findings (1-2 paragraphs)
  ├── Identification strategy preview (1 paragraph)
  ├── Contribution to literature (1-2 paragraphs)
  ├── Mechanism/theory preview (optional, 1 paragraph)
  └── Roadmap paragraph (1 paragraph)
Institutional Background / Context (if needed)
Model / Theoretical Framework (if applicable)
Data
Empirical Strategy / Identification
Results
  ├── Main results
  ├── Heterogeneity
  └── Mechanisms
Robustness / Falsification Tests
Conclusion (short, 1-2 pages)
```

Key conventions:
- **No separate Literature Review section.** Literature is woven into the Introduction's
  contribution paragraphs.
- **Introduction previews results.** Unlike natural science, the reader should know the
  main finding by the end of the Introduction.
- **Conclusion is short and does NOT introduce new results.** It restates contribution,
  discusses policy implications, and acknowledges limitations.
- **Footnotes are heavily used** for tangential points, robustness details, and data notes.

#### Political Science (APSR, AJPS, JOP, IO, World Politics)

```
Introduction (moderate length)
  ├── Puzzle or question
  ├── Argument preview
  └── Contribution
Theory / Argument
  ├── Theoretical framework
  ├── Hypotheses (explicit, numbered)
  └── Observable implications
Research Design
  ├── Case selection / data
  ├── Identification strategy (for quantitative)
  ├── Measurement
  └── Model specification
Results / Analysis
  ├── Main findings
  ├── Hypothesis tests
  └── Alternative explanations
Discussion (sometimes merged with results)
Conclusion
```

Key conventions:
- **Hypotheses are explicit and numbered** (H1, H2, H3).
- **Theory section is substantial** and derives testable implications.
- **Alternative explanations must be addressed**, not just robustness checks.

#### Psychology (Psychological Science, JPSP, Journal of Experimental Psychology)

Follows strict **APA-style IMRaD** with specific sub-requirements:

```
Introduction
  ├── Phenomenon and significance
  ├── Theoretical background
  ├── Gap and present research
  └── Hypotheses or research questions
Method
  ├── Participants (with power analysis)
  ├── Materials / Measures
  ├── Procedure
  └── Design and analysis plan
Results
  ├── Manipulation checks
  ├── Main analyses
  ├── Exploratory analyses (clearly labeled)
  └── Effect sizes and confidence intervals
Discussion
  ├── Summary of findings
  ├── Theoretical implications
  ├── Limitations
  ├── Future directions
  └── Conclusion
```

Key conventions:
- **Pre-registration status must be stated** if applicable.
- **Effect sizes are mandatory**, not just p-values.
- **Exploratory analyses must be clearly separated** from confirmatory analyses.
- **APA formatting**: numbers, statistics, and reporting follow strict guidelines.

#### Sociology (ASR, AJS, Social Forces)

```
Introduction
  ├── Social phenomenon and significance
  ├── Theoretical framing
  └── Contribution preview
Literature Review / Theoretical Framework
  ├── Key debates and intellectual traditions
  ├── Theoretical positioning
  └── Hypotheses or expectations
Data and Methods
  ├── Data source and sample
  ├── Variables and measurement
  ├── Analytic strategy
  └── Limitations of the approach
Results / Findings
Discussion
  ├── Interpretation within theoretical framework
  ├── Broader implications
  └── Limitations and future work
Conclusion
```

Key conventions:
- **Literature review is a substantial, separate section** (unlike economics).
- **Theoretical positioning is central** — the paper situates itself within intellectual
  traditions (e.g., institutional theory, cultural sociology, stratification).
- **Qualitative work has different conventions**: thick description, analytic memos,
  reflexivity statements.

### 3. The "Cochrane Introduction" for economics

This is the single most important structural convention in modern economics writing.
A strong economics introduction follows this template:

1. **First paragraph**: State the question and why it matters (policy relevance, theoretical importance, or empirical puzzle).
2. **Second paragraph**: "In this paper, we..." — what the paper does, in concrete terms.
3. **Third paragraph**: Preview of main findings with key numbers.
4. **Fourth paragraph**: How the identification works (what variation is exploited, what threats are addressed).
5. **Fifth paragraph(s)**: Contribution to literature — position relative to specific papers, not vague fields.
6. **Optional**: Mechanism preview, theoretical contribution.
7. **Last paragraph**: Roadmap ("The remainder of this paper is organised as follows...").

Every sentence in the Introduction should either (a) motivate the question, (b) describe what the paper does, (c) preview a finding, or (d) position relative to existing work. Anything else is bloat.

### 4. Causal language is the #1 priority

In social-science writing, the distinction between **causal claims** and **associational claims** is not a style choice — it is a matter of scientific integrity. The language must match the identification strategy.

| Identification strength | Appropriate language |
|------------------------|---------------------|
| Randomised experiment (RCT) | "X causes Y", "the effect of X on Y", "X increases Y by Z%" |
| Quasi-experiment (IV, RDD, DID) | "X causes Y" (with caveats), "the causal effect of X", "we estimate that X leads to..." |
| Selection-on-observables (matching, controls) | "X is associated with Y", "conditional on controls, X predicts Y" |
| Descriptive / correlational | "X correlates with Y", "X is related to Y", "there is a positive relationship between X and Y" |
| Qualitative / interpretive | "the evidence suggests", "informants described", "the pattern indicates" |

**Forbidden upgrades** (always flag these):
- "X correlates with Y" → "X causes Y" (unless identification supports it)
- "X predicts Y" → "X determines Y"
- "association" → "effect" (without causal design)
- "we find" → "we prove"

### 5. Write for the social-science reader

Social-science readers follow a stable sequence:

1. What is the question, and why should I care?
2. What is the contribution — what do we learn that we didn't know?
3. How credible is the identification / research design?
4. What are the main results?
5. How robust are they? What are the threats?
6. What are the implications and boundaries?

Polishing should help the paper answer these questions in this order.

### 6. Protect the core argument

The paper's core argument includes:

- the research question the paper actually answers
- why that question matters (policy, theory, or empirical puzzle)
- how the paper identifies the answer (causal strategy, research design)
- what the main findings are
- what the findings imply and where they stop

AI may help polish, structure, or compare phrasings. AI should not invent or author
the core argument, identification strategy, or theoretical framework. If the argument
is weak or the identification is not credible, expose that weakness rather than hiding
it under polished language.

### 7. Diagnose the failure mode before editing

Before rewriting, identify the main problem:

- wrong paper structure for the discipline
- causal language stronger than the identification supports
- missing or weak contribution statement
- identification strategy not clearly explained
- results and discussion mixed together
- literature review is a catalogue, not an argument
- missing robustness / threats to identification
- overclaiming in the conclusion
- sentence-level clutter only

Prioritize in this order:

`discipline structure → causal language → contribution → identification → section logic → paragraph logic → sentence polish`

## Section responsibilities (social science)

### Introduction

Economics: long, previews everything (see Cochrane Introduction above).
Political science: moderate, states puzzle, argument, and contribution.
Psychology: moderate, states phenomenon, theory, gap, and hypotheses.
Sociology: moderate, states phenomenon, theoretical frame, and contribution.

Universal rules:
- State the question clearly in the first paragraph.
- Make the contribution explicit — what does the reader learn?
- Do not hide the main finding. Social-science introductions preview results.

### Identification / Empirical Strategy

This section is unique to quantitative social science. It must:
- State what variation is exploited for identification
- Name the estimating equation or research design
- Discuss threats to identification (confounders, selection, measurement error)
- Explain why the design is credible
- Address the exclusion restriction (for IV), parallel trends (for DID), or manipulation (for RDD)

Never write vaguely. Replace:
- ❌ "We control for potential confounders"
- ✅ "We include state and year fixed effects to absorb time-invariant state characteristics and common time shocks. The identifying variation comes from within-state changes in X over time."

### Results

Results state what was found. Social-science conventions:
- Reference tables and figures explicitly: "Column 3 of Table 2 shows..."
- Report point estimates, standard errors, confidence intervals, and effect sizes.
- Distinguish main results from heterogeneity and mechanisms.
- Do not interpret causally unless the identification supports it.
- Clearly separate exploratory from confirmatory analyses (psychology).

Tense: present tense for discussing results in tables/figures ("Table 3 shows..."),
past tense for describing what was done ("We estimated...").

### Discussion

Discussion explains what the findings mean. It should address:
- How the findings relate to existing theory and evidence
- What mechanisms might explain the results
- What the policy implications are (if applicable)
- What limitations constrain the interpretation
- What the results do NOT show

In economics, Discussion is often merged into the Results section. A separate Discussion
section is standard in psychology and sociology but rare in economics.

### Conclusion

Social-science conclusions should be **short** (1-2 pages in economics, slightly longer elsewhere).

Three-part close:
1. Restate the contribution in one sentence.
2. Summarize the key finding with the main number.
3. State the implication with a clear boundary.

Do not:
- Introduce new results or data
- Repeat the entire paper
- End with vague calls for future research without specifics
- Overclaim policy implications beyond what the evidence supports

### Abstract

Social-science abstract structure:

1. Motivation / question (1-2 sentences)
2. What this paper does — design and data (1-2 sentences)
3. Main findings with key numbers (2-3 sentences)
4. Implication (1 sentence)

Economics abstracts are typically 100-150 words. Psychology abstracts follow APA format
(structured or unstructured, typically 150-250 words).

### Title

Social-science titles should be:
- Informative about the question AND the finding
- Searchable
- Concise (economics: typically ≤ 12 words; psychology allows longer)

Common patterns:
- Question form: "Does X cause Y? Evidence from Z"
- Finding form: "X increases Y: Evidence from a natural experiment"
- Descriptive: "The effect of X on Y"
- Two-part with colon: "Theory label: Specific finding"

Avoid:
- Clickbait hooks without substance
- Unverified "first" claims
- Jargon that limits readership

## Sentence and paragraph control

### Sentence rules

- Keep every sentence at `<= 30` words.
- If any sentence exceeds `20` words, check whether it contains more than one main proposition.
- The last sentence of a paragraph is often the weakest. Check it explicitly.
- Prefer one core subject-verb proposition per sentence.
- Use active voice for the paper's own contributions ("We estimate...", "We find...").
- Use passive voice when the agent is irrelevant ("Data were collected from...").

### Paragraph rules

- Each paragraph should have one controlling idea followed by support.
- First sentence states the point; remaining sentences provide evidence, qualification, or elaboration.
- If a new idea appears, start a new paragraph.
- Use thematic linking, not repetitive "This suggests..." openings.

### Causal vs associational sentence types

Causal sentences (use only with strong identification):
- `X increases Y by Z%`
- `The effect of X on Y is...`
- `We estimate a causal effect of...`
- `The treatment leads to...`

Associational sentences (use when identification is weaker):
- `X is associated with Y`
- `X predicts Y`
- `There is a positive correlation between X and Y`
- `Conditional on controls, X is related to Y`

Interpretive sentences (Discussion):
- `One possible mechanism is...`
- `This finding is consistent with models of...`
- `The evidence suggests that...`
- `These results should be interpreted with caution because...`

### Chinese-to-English mode

When the source is Chinese or strongly Chinese-influenced English:

- extract the core propositions first
- do not translate clause-by-clause mechanically
- reconstruct explicit logical links: contrast, cause, implication, limitation
- verify causal language against the identification strategy
- verify discipline-specific terminology (e.g., 工具变量 → instrumental variable, 双重差分 → difference-in-differences, 断点回归 → regression discontinuity)
- keep key technical terms stable
- convert Chinese academic conventions to target-journal conventions

## Citation, ethics, and AI boundaries

### Position attribution clearly

Social-science citation is a positioning tool. Make it clear:

- how the paper builds on prior work ("Following Smith (2020), we...")
- how the paper differs from prior work ("Unlike Jones (2019), who studied X, we examine Y")
- which specific contribution each citation supports

### Citation format

Social sciences use **author-year format** (APA, Chicago, Harvard):
- In text: "Smith (2020) finds..." or "...has been documented (Smith 2020; Jones 2021)"
- Not numbered superscripts

### What needs citation

- Someone else's theory, framework, or argument
- Empirical findings you reference
- Methods, identification strategies, or datasets you adopt
- Measurements or scales you use

### Overclaim control

Social-science specific overclaim checks:
- ❌ "We prove that X causes Y" → ✅ "We find evidence that X causes Y"
- ❌ "This definitively shows..." → ✅ "These findings suggest..."
- ❌ "Our results are the first to..." → ✅ "To our knowledge, this is among the first studies to..."
- ❌ "Policy should immediately..." → ✅ "These findings are consistent with policies that..."
- ❌ Causal language without causal identification
- ❌ External validity claims without supporting evidence

### AI traffic-light boundary

`Green`: generally acceptable with author verification
- improve grammar, clarity, concision, or tone
- generate outline options or paragraph structures
- produce alternative titles or abstract phrasings
- translate with causal-language and terminology checks
- restructure sections to match discipline conventions

`Yellow`: allowed only with strong human control
- explain identification strategy for wording support
- draft literature positioning frameworks
- help with statistical reporting language

`Red`: generally inappropriate
- ask AI to construct the identification strategy
- insert AI-generated references, data, or empirical results
- use AI to fabricate theoretical arguments or causal mechanisms
- upload unpublished manuscripts or peer-review material to public models

## Output format

Default output:

1. The polished text as plain prose, not in a code block.
2. `Revision notes:` with `3-5` short bullets on the major structural and stylistic changes.
3. If the rewrite changed causal language or section structure, say so explicitly.

If the user asks for side-by-side revision, provide:

- `Original`
- `Polished`
- `Why changed`
