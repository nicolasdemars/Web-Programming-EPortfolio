---
name: cv-domain-integrity
description: Apply the CV Builder's non-inference and explicit-state rules when a task changes, reviews, or tests Professional Experience, Education Entry, Structured Date, Legacy Entry, persistence, migration, Draft, Preview, Export, or validation.
---

# CV domain integrity

Use the repository's domain vocabulary and preserve the distinctions recorded in `CONTEXT.md` and `docs/adr/`.

Before changing a CV domain task:

1. Read `CONTEXT.md` and every ADR relevant to the area.
2. Name CV facts with the glossary terms: `Professional Experience`, `Education Entry`, `Structured Date`, `Structured Entry`, `Legacy Entry`, `Draft`, `Preview`, and `Export`.
3. Preserve unknown information as unknown. Never infer structured facts from a `Legacy Entry`, invent date precision, or use placeholder dates.
4. Preserve stable entry identity and the `structured`/`legacy` distinction. Use explicit conversion or migration when changing variants.
5. Keep `Draft`, `Preview`, saved state, and `Export` distinct; saving and exporting remain explicit operations.
6. Check the applicable ADRs and state any conflict before editing.

Done means the change, review, or test accounts for every applicable rule above and leaves no unexplained domain synonym or inferred value.
