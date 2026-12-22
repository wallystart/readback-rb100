# Changelog

## v0.3 — 2026-12-22

- The core rules have two parts: meaning (18 rules) and style (13 rules). Meaning rules come first. A style finding never blocks a task.
- Fewer rules: 31, down from 36. S3 is part of S1. L5 is part of L4. L6 is part of L1. L7 is part of K1. L8 is part of W2. ES4 is part of K1.
- Layers: the core is always loaded. The vocabularies and the language packs are loaded only to write or rewrite.
- Skill: each finding has an impact. The two-readers test for meaning findings. Default mode is `review`.
- Skill: a rewrite lists each requirement and checks it is kept. Open questions go to their own section. Statements of fact stay statements.
- Skill: no findings for unapproved verbs, schema details, or values with a domain convention.
- The skill includes the English vocabulary.
- New skill tests in `tests/v03/`.
- README: honest results and a section "What it does not do".

## v0.2 — 2026-12-21

- New rule group L (languages): one prose language per text, code always in English, identifiers in backticks, no mixed sentences, loanwords only from the language pack, explicit response language.
- New Spanish language pack in `lang/es/`: core rules, approved verbs, words to avoid, loanwords, and Spanish rules ES1 to ES4.
- New template for language packs in `lang/_template/`.
- TERMS template: table format for teams with two or more languages.
- New rule T6: put checks in the steps.
- W6: name the unit of each count. T4: list all values of a fixed field. L2: status codes are code.
- New Vale style `ReadbackES` for Spanish prose.
- New Spanish example and the first weak-reader test results in `tests/weak-reader/`.
- The skill includes the language packs.
- New `README.es.md`.
- Test 2 (same information, different style). T3: a step and an output that disagree are two copies of one rule. K4: give the scope of each rule. New contradiction test. The skill checks contradictions and scope.

## v0.1 — 2026-12-21

- First draft: rule groups W, S, K, T, and R; vocabulary; skill; adapters; optional Vale style.
