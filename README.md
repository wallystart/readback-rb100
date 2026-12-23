# Readback (RB-100)

[Español](README.es.md)

**A controlled language for humans and AI agents.**
Specification code: RB-100. Say "Readback". Cite "RB-100".
One term, one meaning. One sentence, one instruction. Before a long or risky task, the answer reads back the task.

```text
Before:      Validate the curated mappings as needed and handle collisions properly.
Skill asks:  What is a collision? What do you do when you find one?
After:       Check each source value against the reference mappings.
             If a source value has 2 or more target values, report the source value. Stop.
```

In `review` and `rewrite`, the skill does not invent values. It asks, or it marks them `[VALUE NEEDED]`. The author wrote the answers.
In `write`, the skill can choose a value, and it marks its main choices as assumptions. In an audit, it missed 1 choice.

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
more frequently than a small model. You find the error only when the output is wrong.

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

- Core rules (paste into any AI): [`readback.md`](readback.md)
- Full spec with examples: [`SPEC.md`](SPEC.md)
- Approved verbs: [`vocabulary/verbs.md`](vocabulary/verbs.md)
- Words to avoid: [`vocabulary/avoid.md`](vocabulary/avoid.md)
- Before and after: [`examples/`](examples/)
- Test results: [`tests/`](tests/)

## Other languages

Readback works in any language. Code stays in English. Prose uses one language per text.

| Language | Pack | Status |
|---|---|---|
| English | [`readback.md`](readback.md), [`vocabulary/`](vocabulary/) | Reference |
| Spanish | [`lang/es/`](lang/es/) | Complete |
| Other | [`lang/_template/`](lang/_template/) | Contributions welcome |

A language pack gives the approved verbs, the words to avoid, and the strength keywords (DEBE, DEBERÍA, PUEDE in Spanish).
It also lists the accepted English loanwords, for example "el pipeline" and "el commit".

A prompt in Spanish starts with one line:

```text
Idioma: es. Idioma de respuesta: es. Código: en.
```

If your team uses two languages, map each term in [`TERMS.md`](TERMS.template.md):
one column for each language, one column for the identifier in code.

## Does it work?

We ran five small tests. All model runs used Claude models: Haiku, Sonnet, and Opus. Each run used a new session.
The method, the prompts, and the results are in [`tests/`](tests/). The repo does not publish the raw outputs of the tests.

1. **Vague prompt against Readback prompt.** Haiku read each prompt 3 times. With the vague prompt, the 3 runs read
   3 different tasks. With the Readback prompt, the 3 runs gave the same steps and stop conditions.
   One detail still varied: the function signature, in 1 of 3 runs. The next version of the prompt fixed it.
2. **Same information, free style against Readback.** Haiku, 3 runs each. Most of the gain comes from the information.
   The rules make the author write the facts that a model otherwise guesses. The style still changed the control flow.
   Stops in the middle of a paragraph reached the code in 0 of 3 runs. Stops in numbered steps reached it in 3 of 3.
3. **The skill itself.** Sonnet ran the skill. Claude Opus compared 1 of the 3 rewrites, a data spec, with its original.
   The final run lost 0 requirements and invented 0 values. The first run added 1 requirement, and we fixed the skill.
   On 2 clear texts, the first review gave 8 and 4 meaning findings, with noise. We changed the skill with these
   same texts. After the change, the review gave 5 and 2. Opus called the result "mostly useful, with mild annoyance".
4. **Two audits by a separate Claude Code session that the author started.** It is not an independent third party.
   Each audit wrote 4 new texts and tested the skill on them.
   - First audit (v0.3): the spec rewrite lost 0 of 18 requirements. On a clear runbook, the auditor judged 3 of 5
     meaning findings as real gaps and 2 as noise. On a vague prompt, the rewrite stopped Haiku from inventing a
     threshold in 3 of 3 runs. The same rewrite weakened 3 of 15 requirements, changed 1, and added 1. The skill
     listed the 3 weakened requirements as open questions, not as weakened.
   - Second audit (v0.3.1): on a clear runbook, 1 of 3 meaning findings was noise. A second run on the same text gave
     6 findings, and 3 of them were noise. On a vague prompt, the rewrite weakened 1 of 16 requirements. A data spec
     had an undefined case that the skill did not find.

5. **v0.4 draft.** The mode `terms` found 4 of 4 planted synonym groups in a sample repo of 5 files. On 3 real repos, it found 34 groups: 15 real, 14 minor, and 5 noise. 127 of 130 cited locations pointed to the term. One of the 3 repos is this repo. On a private repo (177 files), it found 14 groups: 7 real, 6 unclear, and 1 noise.
   The rules for dates and numbers gave a finding for each planted case in 4 of 4 runs.
   The cases were `by Friday`, `1/2`, `1.000`, and a percentage with no base.
   An audit of v0.4 ran one review 5 times. It gave 5 to 7 meaning findings, and 4 findings appeared in fewer than 3 of 5 runs.

The tests are small, and all of them use one family of models. Open problems are in [`tests/`](tests/).

## What it does not do

- It does not check the content against the facts. It checks if the text can be read in one way only.
  A data spec still needs a review by a person who knows the data.
- On a text that is already clear, it finds less. That is the expected result.
- It can report noise. In the audits, 1 to 3 meaning findings on a clear text were noise.
- The results change between runs. Two runs on the same text gave 3 and 6 findings.
- It can miss a case that the text does not define.
- A rewrite can weaken a requirement without a report. Read the preservation check, and compare the rewrite with your original.

## Use it

Pick one option. Each option takes less than 2 minutes.

### Any chat (Claude, ChatGPT, Gemini, Copilot Chat)

1. Open [`readback.md`](readback.md). Copy all the text.
2. Paste it into the custom instructions or the project instructions of your AI tool.

The core rules are enough for most work. The skill adds more checks for a rewrite: a list of each requirement, and a check that the rewrite keeps each one. We tested an earlier version of the core rules with ChatGPT and Gemini. Both models found the main problems. Both models also invented values in the rewrite.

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
The skill has 4 modes: `review`, `rewrite`, `write`, and `terms`. A review lists each finding with its rule ID. The mode `terms` reads the docs, prompts, and code comments of a repo, finds one concept with two or more names, and proposes a `TERMS.md`. Above 200 files, it asks which folders to read.

### Optional: lint with Vale

[Vale](https://vale.sh) is a prose linter. You do not need it to use Readback.

1. Install Vale.
2. Copy the folder [`tools/vale/styles/`](tools/vale/styles/) and the file [`tools/vale/.vale.ini`](tools/vale/.vale.ini) to the root of your repo.
   The config file and the `styles/` folder must be in the same folder.
3. From the root of your repo, run `vale docs/`.

The config checks English prose with the `Readback` style, and files named `*.es.md` with the `ReadbackES` style.

Vale only checks word lists and patterns. It finds the words in its lists, long sentences, and regular passive
forms. It does not find irregular passives ("were sent"), two terms for one concept (W1), or most mixed-language
sentences. Use the skill for a full review. Do not lint `SPEC.md` and the `vocabulary/` files: they quote the words to avoid.

## Mark a text as Readback

Add this line at the end of a document or a prompt:

```text
Written in Readback (RB-100, v0.4), profile: prompts.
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

Written in Readback (RB-100, v0.4), profile: docs.
