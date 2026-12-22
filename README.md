# Readback (RB-100)

[Español](README.es.md)

**A controlled language for humans and AI agents.**
Specification code: RB-100. Say "Readback". Cite "RB-100".
One term, one meaning. One sentence, one instruction. Every answer reads back the task.

```text
Before:  Validate the curated mappings as needed and handle collisions properly.
After:   Check each source value against the reference mappings.
         If a source value has 2 or more target values, report the source value. Stop.
```

## Why

In aviation, a pilot reads back each instruction from air traffic control. A wrong
word can cause an accident. For this reason, aviation uses a controlled language.
For maintenance documentation, the aerospace industry uses
[ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) (STE).
STE limits the words and the grammar, so that each reader gets one meaning.

STE is written for aerospace maintenance. It has no rules for prompts, agent
instructions, or AI responses. Readback applies the same idea to AI work.

AI work has the same problem. You write an instruction. A model interprets it.
If a word has two meanings, the model chooses one. A strong model chooses well
more frequently than a weak model. You find the error only when the output is wrong.

Readback moves the work from the model to the text. The goal: each sentence has
one reading, and each gap in the text becomes an explicit question, not a silent guess.

## What it covers

| Profile | Text | Example |
|---|---|---|
| `docs` | Text for people | README, runbook, design doc |
| `prompts` | Text for models | System prompt, SKILL.md, AGENTS.md |
| `responses` | Text from models | Chat answer, agent report, PR summary |

## The rules in one page

The rules have two levels. **Meaning** rules: a violation can make two readers do different things. **Style** rules: a violation only makes the text slower to read. The skill reports meaning findings first, and a style finding never blocks a task.


| Group | Rules |
|---|---|
| **W — Words** | One term per concept. Define project terms. Use approved verbs. No vague words. Expand abbreviations. Exact values. |
| **S — Sentences** | One instruction per sentence. 20 words or fewer. Start with the verb. Active voice. Condition first. No double negatives. |
| **K — Keywords** | MUST, MUST NOT, SHOULD, SHOULD NOT, MAY. State defaults. State when to stop. State what is not allowed. |
| **T — Structure** | Numbered steps. Notes out of steps. Each rule once. Inputs and outputs. Goal first. |
| **L — Languages** | One prose language per text. Code always in English, identifiers in backticks. No mixed sentences. Loanwords only from the language pack. State the response language. |
| **R — Responses** | Read back the task. Keep the terms of the request. Label Confirmed, Assumption, Unknown. Say what you did not do. Result first. |

- Compact rules (paste into any AI): [`readback.md`](readback.md)
- Full spec with examples: [`SPEC.md`](SPEC.md)
- Approved verbs: [`vocabulary/verbs.md`](vocabulary/verbs.md)
- Words to avoid: [`vocabulary/avoid.md`](vocabulary/avoid.md)
- Before and after: [`examples/`](examples/)
- Test results: [`tests/weak-reader/RESULTS.md`](tests/weak-reader/RESULTS.md)

## Other languages

Readback works in any language. Code stays in English. Prose uses one language per text.

| Language | Pack | Status |
|---|---|---|
| English | [`readback.md`](readback.md), [`vocabulary/`](vocabulary/) | Reference |
| Spanish | [`lang/es/`](lang/es/) | Complete |
| Other | [`lang/_template/`](lang/_template/) | Contributions welcome |

A language pack gives the approved verbs, the words to avoid, the strength keywords
(DEBE, DEBERÍA, PUEDE in Spanish), and the accepted English loanwords ("el pipeline", "el commit").

A prompt in Spanish starts with one line:

```text
Idioma: es. Idioma de respuesta: es. Código: en.
```

If your team uses two languages, map each term in [`TERMS.md`](TERMS.template.md):
one column for each language, one column for the identifier in code.

## Does it work?

We ran three small tests. Each run used a new session without other context. Details: [`tests/`](tests/).

- **Vague prompt against Readback prompt** (small model, 3 runs each). With the vague prompt, the 3 runs read
  3 different tasks. With the Readback prompt, the 3 runs gave the same steps, stop conditions, and function.
- **Same information, free style against Readback** (small model, 3 runs each). Most of the gain comes from the
  information: the rules make the author write the facts that a model otherwise guesses. The style still changed
  the result on control flow: stops in the middle of a paragraph reached the code in 0 of 3 runs; stops in
  numbered steps, in 3 of 3.
- **The skill itself** (v0.3). An independent reviewer compared each rewrite with its original: no requirement
  lost, no value invented. On texts that were already well written, the review found 2 to 5 real gaps and no
  invented problems. The reviewer called the result "mostly useful", and about 1 in 4 open questions "box-ticking".

The tests are small: a few tasks, two models, about 30 runs. Each test found gaps in the rules or the skill,
and each gap became a change.

## What it does not do

- It does not check if the content is correct. It checks if the text can be read in one way only.
  A review of a data spec still needs a person who knows the data. In our test on a real spec,
  a domain review and a Readback review found different problems, and both were useful.
- On a text that is already clear, it finds less. That is the expected result.
- It can ask questions that the author finds obvious. The skill drops a finding when it cannot name
  two different readings, but some questions remain.

## Use it

Pick one option. Each option takes less than 2 minutes.

### Any chat (Claude, ChatGPT, Gemini, Copilot Chat)

1. Open [`readback.md`](readback.md). Copy all the text.
2. Paste it into the custom instructions or the project instructions of your AI tool.

To use it one time, paste the text at the start of the chat.
For Spanish, use [`lang/es/readback.es.md`](lang/es/readback.es.md).

### Repos with coding agents (Codex, Copilot, Cursor, Claude Code, and others)

1. Copy [`readback.md`](readback.md) to the root of your repo.
2. Copy the text of [`adapters/AGENTS.snippet.md`](adapters/AGENTS.snippet.md) into your `AGENTS.md`.
   If you use `CLAUDE.md` or `.github/copilot-instructions.md`, paste it there.
3. Optional: copy [`TERMS.template.md`](TERMS.template.md) to `TERMS.md`. Add your project terms.

Many coding agents read `AGENTS.md`, for example Codex, Copilot, and Cursor.

### GitHub Copilot, scoped instructions

Copy [`adapters/copilot/readback.instructions.md`](adapters/copilot/readback.instructions.md)
to `.github/instructions/` in your repo. Change `applyTo` to limit the files.

### Tools that support Agent Skills (SKILL.md)

Copy the folder [`skills/readback/`](skills/readback/) to the skills folder of your tool.
For example, in Claude Code: `.claude/skills/readback/`. In the Claude app, zip the folder
and add it as a skill.

Then ask: "Review this prompt with Readback" or "Rewrite this README in Readback". The default mode is `review`: it changes nothing.
The skill includes the language packs. It detects the language of the text.
The skill has 3 modes: `write`, `review`, and `rewrite`. A review lists each problem with its rule ID.

### Optional: lint with Vale

[Vale](https://vale.sh) is a prose linter. You do not need it to use Readback.

1. Install Vale.
2. Copy [`tools/vale/styles/`](tools/vale/styles/) and [`tools/vale/.vale.ini`](tools/vale/.vale.ini) to your repo.
3. Run `vale docs/`.

The config checks English prose with the `Readback` style and files named `*.es.md` with
the `ReadbackES` style. ReadbackES also finds English words inside Spanish sentences (L4),
the impersonal "se" (ES2), and gerunds that chain actions (ES3).

The Vale rules find vague words, hidden strength (should, may), long sentences,
passive voice, and double negatives. They cannot find two terms for one concept (W1).
Use the skill or a review for W1. Do not lint `SPEC.md` and the `vocabulary/` files:
they quote the words to avoid.

## Mark a text as Readback

Add this line at the end of a document or a prompt:

```text
Written in Readback (RB-100, v0.3), profile: prompts.
```

## Contribute

Readback is a draft. To propose a change to a rule, open an issue with:

1. The rule ID.
2. A real text that the rule makes worse, or a real failure that no rule prevents.
3. Your proposed text for the rule.

To change the core rules, edit `readback.md`. Then run `python scripts/sync.py`.
The script copies the rules to the skill and the Copilot adapter.

## Credits and relation to other standards

Readback takes general principles from these sources:

| Source | What Readback takes |
|---|---|
| [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) | The idea of a controlled language: approved words, one meaning per word, short sentences. |
| [ISO 24495-1, Plain language](https://www.iso.org/standard/78907.html) | The goal: the reader finds, understands, and uses the information. |
| [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) | The strength keywords MUST, SHOULD, and MAY. |

### What Readback does not do

- Readback does not copy text from ASD-STE100. The rules, the vocabulary, and
  the examples in this repo are original work.
- Readback does not include or redistribute the ASD-STE100 dictionary or its writing rules.
  To use STE, get the specification from the official site.
- Readback is not a version, an extension, or an implementation of ASD-STE100.
  A text that conforms to Readback does not conform to ASD-STE100.
- Readback is not affiliated with, endorsed by, or approved by ASD, the STE
  Maintenance Group (STEMG), or ISO.
- "ASD-STE100" and "Simplified Technical English" belong to ASD. This repo uses
  these names only to identify the source of the idea.

If you own rights in one of these sources and see a problem, open an issue.
We will fix it.

## License

MIT. See [LICENSE](LICENSE).

---

Written in Readback (RB-100, v0.3), profile: docs.
