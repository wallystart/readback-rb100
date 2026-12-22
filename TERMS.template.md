# Terms

Copy this file to your project as `TERMS.md`. Add one entry per concept.
Use only these terms in docs, prompts, and AI responses (rule W1).

Format: **term** — one-sentence meaning. Not: words that readers MUST NOT use for this concept.

## Data

- **source table** — the table that a pipeline reads. Not: input, origin, raw table.
- **target table** — the table that a pipeline writes. Not: output, destination, sink.
- **business key** — the columns that identify one business object. Not: natural key, ID.
- **physical key** — the columns that identify one row in the table. Not: primary key, unique key.
- **load** — one run that writes data into a target table. Not: ingest, push, sync.

## AI

- **agent** — a model that runs tools in a loop to complete a task. Not: bot, assistant.
- **skill** — a folder with a SKILL.md file that gives an agent instructions for one task. Not: plugin, recipe.
- **tool** — a function that an agent can call. Not: action, capability.
- **context** — the text the model receives in one request. Not: memory, knowledge.

## Project

Add your project terms here. Delete the examples that you do not use.

## Teams with two or more languages (rule W2)

If your team writes prose in two or more languages, use a table instead of the lists.
Add one column for each language. The `Code` column is the identifier in code, always in English.
The same row is the same concept in every language.

| Concept | en | es | Code |
|---|---|---|---|
| The table that a pipeline reads | source table | tabla de origen | `src_*` |
| The table that a pipeline writes | target table | tabla destino | `tgt_*` |
| The columns that identify one business object | business key | clave de negocio | `bus_key` |
| One run that writes data into a target table | load | carga | `load_id` |
| Words that readers MUST NOT use for "source table" | input, origin | entrada, fuente, input | — |
