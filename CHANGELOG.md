# Changelog

## v0.4 (draft, branch `v0.4`)
- New `TERMS.md` with the terms of this project. The mode `terms` found the groups in this repo. One term each now for: core rules, run (`ejecución`), small model, and remove duplicates (`quitar duplicados`).
- Tests: the mode `terms` on 3 public repos and 1 private repo (counts only) (test 3 in `tests/v04/RESULTS.md`).
- Mode `terms`: MUST NOT skip a file as a copy without a check. Search each location before citing it. `TERMS.template.md` is now in the skill folder. The summary line separates files opened, seen only in search results, skipped, and out of scope. New section "Other findings" for contradictions that are not groups of names. After a second private run: files in skipped folders are not counted, the example gives 2 locations for each name, and the skill opens prose files and searches code files for comments.
- W6: dates as `YYYY-MM-DD`, deadlines with a time zone, numbers without formats that change between languages, percentages with a base.
- K2: state what to do when a value is missing: ask, assume and label, or stop. The default is to ask.
- T4: state who reads the output, its length, and the test that it must pass.
- Skill: new mode `terms`. It finds one concept with two or more names across a repo and proposes a `TERMS.md`.
- Vale: new `Dates` rules for English and Spanish.
- New tests in `tests/v04/` and `tests/other-models/`.
- `readback.md` has a new section "When you review or rewrite a text": do not invent values, keep the meaning, and do not choose between two readings. A test with ChatGPT and Gemini showed that a model with the core rules only invents values.
- Fixes from the audit of v0.4: numbers in the examples follow W6, the skill checks R1, R3, and R4 for the profile `responses`, the README states the limits of `terms` and the stability results.

## v0.3.2 — 2026-12-22

Fixes from the second audit. The rules did not change.

- README: the audits are by a session that the author started, not by a third party. Results of the second audit. Results change between runs. The skill can miss an undefined case.
- README: the claim "does not invent values" applies to `review` and `rewrite`. In `write`, the skill marks each chosen value as `[ASSUMED]`.
- Fixes in `tests/audit/RESULTS.md` and `tests/README.md`.

## v0.3.1 — 2026-12-22

Fixes from the external audit in `tests/audit/`. The rules did not change.

- README: each claim now matches the test results. The tests name the models. The first example shows the question of the skill.
- New `tests/README.md` with an index of the tests and a list of open problems.
- Skill: a removed vague word stays as an open question. The preservation check compares strength words one by one. A prompt rewrite starts with the language line (L1).
- Examples: a note says that the author wrote the values in the After text.
- Vale: "Cuando" is not a gerund. New vague words: some, recent, large. The README states what Vale cannot find.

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
