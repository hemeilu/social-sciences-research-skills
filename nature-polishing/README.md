# `nature-polishing` skill — Social Science Edition

An academic-writing skill for polishing, restructuring, and translating manuscript prose
into publication-quality English for top social-science journals.

Covers discipline-specific structures for economics (AER/QJE), political science
(APSR/AJPS), psychology (Psychological Science), and sociology (ASR/AJS).

## Core design principles

1. **Causal language calibration is the #1 priority.** The language must match the
   identification strategy. This overrides all other editing rules.
2. **Discipline determines structure.** An economics paper has a fundamentally different
   architecture from a psychology paper. Identify the discipline before editing.
3. **Contribution is positioning.** Social-science contribution is about positioning
   relative to specific papers, not about filling a vague "gap."

## Source hierarchy

- `Main strategy`: discipline-specific conventions from top journals (AER, QJE, APSR, Psychological Science, ASR)
- `Reference support`: phrase families, causal language calibration, and style checks

## File structure

```text
nature-polishing/
├── SKILL.md                              ← skill trigger & main architecture
├── README.md                             ← this file
└── references/
    ├── section-moves.md                  ← discipline-specific section structures and move orders
    ├── phrasebank-playbook.md            ← causal language, hedging, transitions, evidence phrases
    ├── style-guardrails.md               ← causal language audit, reporting conventions, terminology
    └── writing-strategy.md               ← paper-level architecture, Cochrane Introduction, diagnostics
```

## When to use

- Polishing an abstract, introduction, results, discussion, or conclusion for a social-science journal
- Restructuring a paper to match discipline-specific conventions (economics vs psychology vs sociology)
- Calibrating causal language to match the identification strategy
- Writing or revising an economics-style "Cochrane Introduction"
- Writing identification / empirical strategy sections
- Translating Chinese academic text into publishable social-science English
- Tightening contribution statements and literature positioning
- Softening overclaims and calibrating evidence-weighted language
- Formatting statistical reporting to discipline standards (APA, economics conventions)

## Key features

| Feature | Description |
|---------|-------------|
| Discipline-specific structures | Economics (Cochrane Intro), political science (theory + hypotheses), psychology (APA IMRaD), sociology (theoretical traditions) |
| Causal language calibration | 5-level hierarchy from RCT ("causes") to descriptive ("correlates with") |
| Forbidden upgrade detection | Flags when causal language exceeds the identification strategy |
| Identification section support | Phrase families for DID, IV, RDD, matching, and RCT designs |
| Chinese-to-English terminology | Social-science-specific: 工具变量→IV, 双重差分→DID, 断点回归→RDD, etc. |
| Statistical reporting | Economics (stars + SE) vs APA (exact p, effect sizes, CI) |
| Contribution positioning | Position relative to specific papers, not vague "gaps" |

## Design intent

The skill should:

- Identify the discipline and paper type before editing anything
- Calibrate causal language to the identification strategy as the first priority
- Restructure sections to match discipline-specific conventions
- Preserve facts, citation intent, and author responsibility
- Improve rhetorical sequencing at paragraph level
- Keep sentences short and readable
- Avoid generic AI prose and unsupported claims
- Never invent identification strategies, theoretical arguments, or causal mechanisms

## Reference map

- `section-moves.md`: discipline-specific section structures, move orders, and phrase patterns for economics, political science, psychology, and sociology
- `phrasebank-playbook.md`: causal language hierarchy, evidence strength verbs, contribution language, identification language, robustness language, transition families
- `style-guardrails.md`: causal language audit, identification terminology, Chinese-to-English social-science terms, discipline-specific reporting conventions (APA vs economics), overclaim checklist
- `writing-strategy.md`: paper-level architecture by discipline, Cochrane Introduction convention, section-level diagnostic, claim-evidence-boundary framework, external validity, null results

## Notes

- The skill is designed for polishing and restructuring, not for fabricating scientific content.
- Causal language calibration is the most important editing rule — it overrides stylistic preferences.
- The reference files are intentionally selective. They are meant to guide choices, not to encourage boilerplate copying.
- When in doubt about causal language, always downgrade rather than upgrade.
