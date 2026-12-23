# Terms

The terms of the Readback project (rule W2). Each row is one concept in English and Spanish.
The `Code` column is the file or label. A dash means that no term applies.

The skill's mode `terms` found most of these groups in this repo. See [tests/v04/RESULTS.md](tests/v04/RESULTS.md), test 3.

| Concept | en | es | Code | Not: |
|---|---|---|---|---|
| The one-page set of rules that an agent always reads | core rules | reglas básicas | `readback.md`, `lang/es/readback.es.md` | page of rules, compact rules, rules file |
| A full description of the standard, with reasons and tests | specification | especificación | `SPEC.md` | — |
| The words that rule W4 forbids | vague words | palabras vagas | — | — |
| The list of words and forms to replace, with a replacement for each (W4, W6, and others) | words to avoid | palabras a evitar | `vocabulary/avoid.md`, `lang/es/avoid.md` | vague words, palabras vagas |
| One item that a review reports, with a rule ID | finding | hallazgo | — | problem, issue |
| One test execution by a model, in a new session | run | ejecución | — | reading, lectura, corrida |
| One meaning that a reader can take from a text | reading | lectura | — | interpretation, interpretación |
| A value that the text does not give | missing value | valor que falta | `[VALUE NEEDED: …]` | missing fact, falta un dato |
| A value that the writer chose without a source | assumption | supuesto | `[ASSUMED: …]` | guess, default |
| A model with less capacity that reads a text for a test | small model | modelo chico | — | weak model, modelo débil |
| The test where small models list what a text asks | weak-reader test | prueba del lector débil | `tests/weak-reader/` | — |
| A review of the repo or the skill by a separate session that the author started | audit | auditoría | `tests/audit/` | external audit, independent review |
| To look at a value and compare it with a rule, with no change | check | verificar | — | verify |
| To take duplicates out of a result, with no deletion of the source data | remove duplicates | quitar duplicados | — | eliminar duplicados |
