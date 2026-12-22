# Example: a skill prompt

Profile: `prompts`. The domain is fictional. The problems are common in real skill files.

## Before

```markdown
## Workflow
Analyze the business keys as needed. The composite key should be tested first and
if duplicates remain the sequence column may be added, unless the entity uses a
different grain. Profile the input dataset using appropriate samples, and validate
the curated mappings against the conformed values (note: some domains have a NULL
CSM, so retry without it). Make sure the results are correct and handle collisions.
```

## After

> Note: the author wrote the values in the After text. The skill does not invent values: it asks for them, or it marks them `[VALUE NEEDED]`.

```markdown
## Terms
- **base key**: the columns order_bus_key, company_nbr, source_code, load_ts.
- **sequence column**: the column seq_nbr.
- **reference mapping**: a row in the view ref.vw_mapping.
- **Company Staging Model (CSM)**: the target column name in a reference mapping.

## Rules
- MUST NOT change any table. All queries are read-only.
- MUST use only the key columns in this section.
- If the entity is not orders_stg or returns_stg, skip the section "Steps".

## Steps
1. Count the duplicate groups on the base key. Use all rows.
2. If the count is 0, report "base key is unique". Stop.
3. Add the sequence column to the base key.
4. Count the duplicate groups on the new key.
5. If the count is more than 0, report "grain unresolved". Stop.
6. Read the reference mappings for each source column. Filter by CSM.
7. If step 6 returns 0 rows, read the reference mappings again without the CSM filter.
8. Check each source value against the reference mappings.

## Output
Return a table with these columns: column, key_status, duplicate_groups, unmapped_values.
```

## What changed

| Rule | Change |
|---|---|
| W1 | "input dataset", "curated mappings", "conformed values" were three names. Now: "reference mapping", defined once. |
| W4 | Removed "as needed", "appropriate", "make sure", "correct", "handle", "some". |
| W5 | "CSM" is expanded in Terms. |
| S1 | The first sentence had 3 actions. Now: one action per step. |
| S5 | "unless the entity uses a different grain" was at the end. Now the condition is first, as its own rule. |
| K1 | "should" and "may" hid the strength. Now: MUST NOT and fixed steps. |
| K3 | The old text had no stop condition. Steps 2 and 5 stop. |
| T2 | The note about NULL CSM was inside a sentence. Now it is step 7. |
| T4 | The old text had no output. Now the output has 4 named columns. |
