# Words to avoid

These words make the reader guess. Each entry gives a replacement.
The optional Vale package in `tools/vale/` checks for most of them.

## Hidden strength

| Avoid | Write instead |
|---|---|
| should, ought to | MUST or SHOULD (see SPEC section 3) |
| may, might, could (in instructions) | MAY, or state the condition |
| try to, aim to, attempt to | MUST, plus the stop condition |
| ideally, preferably | SHOULD, plus the reason to deviate |
| be careful, be mindful | The exact rule: "MUST NOT write to production." |

## Hidden conditions

| Avoid | Write instead |
|---|---|
| as needed, when needed, if needed, if necessary, where applicable | "If <condition>, <action>." |
| appropriate, relevant, applicable, suitable | The criteria: "tables with more than 1,000 rows" |
| sometimes, usually, often, typically, normally | The condition: "If the file is a CSV, ..." |
| as appropriate, as required | The condition, or delete the phrase |

## Hidden quality

| Avoid | Write instead |
|---|---|
| properly, correctly, accurately | The expected result: "The count matches the source count." |
| ensure, make sure | "Check that X. If X is false, <action>." |
| handle, deal with, manage | The action: retry, skip, stop, report |
| robust, comprehensive, seamless, efficient | The measurable property, or delete |
| clean (data) | The rules: trim spaces, remove duplicates on key K |

## Hidden quantity

| Avoid | Write instead |
|---|---|
| some, several, various, many, a few | The number or the full list |
| large, small, big | The threshold: "more than 10 GB" |
| recent, old, soon, quickly | The time: "in the last 7 days", "in 5 minutes" |
| etc., and so on, and more | The full list, or "for example:" before a partial list |

## Unclear words

| Avoid | Write instead |
|---|---|
| e.g. | for example |
| i.e. | that is |
| and/or | "A, B, or both" |
| leverage, utilize | use |
| simply, just, easy, obviously | delete the word |
| it / this / that (at the start of a sentence, two possible nouns) | the noun |
| above, below (in prompts and chats) | the section name or ID |
