# Language pack template

To add a language, copy this folder to `lang/<code>/`. Use the ISO 639-1 code, for example `pt` or `fr`.
Use `lang/es/` as a complete example.

Create these files:

| File | Content |
|---|---|
| `readback.<code>.md` | The core rules of `readback.md`, in your language. Keep the rule IDs. |
| `verbs.md` | Approved verbs. Add a column `en` with the English verb from `vocabulary/verbs.md`. |
| `avoid.md` | Vague words in your language, with a replacement for each one. |
| `loanwords.md` | English technical words that your language uses without translation. Give the form and the gender. List the words that are not loanwords, with the translation. |
| `rules.md` | Rules that apply only to your language. Use IDs with the language code, for example `PT1`. Give the sentence limits for rule S2. |

Rules for a pack:

1. Translate the strength keywords: MUST, MUST NOT, SHOULD, SHOULD NOT, MAY. Write them in capitals.
2. Each verb has one meaning, the same meaning as its English verb.
3. Keep the loanword list short. If a translation is standard in technical writing, use the translation.
4. Open a pull request. Add one before-and-after example in `examples/<code>/`.
