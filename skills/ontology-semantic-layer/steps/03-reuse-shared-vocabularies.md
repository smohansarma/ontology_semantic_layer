# 03-reuse-shared-vocabularies — Map domain terms to established shared vocabularies instead of inventing duplicates

## Preconditions

- Draft domain graph exists with named classes and properties.

## Parameters

- `{domain-vocabulary}` — Shared standard vocabulary to borrow terms from. (e.g. `schema.org`)

## Actions

1. Check general and industry-specific vocabularies before minting custom terms (`[t=17:30]`–`[t=19:13]`):
   - General web / commerce: `schema.org` (products, orders, people, return policies — e.g., `schema:merchantReturnDays` means *the number of days from the delivery date that a product can be returned*).
   - Finance: **FIBO** (Financial Industry Business Ontology — separates loan types and mortgages/claims).
   - Healthcare: **SNOMED** (clinical concept codes and hierarchies such as viral pneumonia → pneumonia → lung disease).
   - Retail / supply chain: **GS1** (global product IDs behind barcodes).
2. Borrow only the terms you need from `{domain-vocabulary}` and map your internal concepts to them.
3. Add your own rules on top: a shared vocabulary alone does not encode your local class hierarchy or policy derivation (for example, `schema.org` alone does not state `Jacket ⊂ Clothing`, so `the 30-day policy applies` is **not derivable** until you add that rule in RDFS/OWL — `[t=19:32]`).

## Success criteria

Every concept covered by an existing standard references its shared term (e.g., `schema:merchantReturnDays`, `schema:Product`), while gaps needing local rules are explicitly noted.

## Caveats

Reusing shared vocabularies still requires mapping effort, and vocabularies alone are not rule sets (`[t=19:32]`).

## Evidence

- [t=19:33] ![frame](../references/frames/shot236.jpg) — "schema:merchantReturnDays — ...the number of days, counts from: the delivery date, that a product can be returned; SCHEMA.ORG ALONE: Jacket ⊂ Clothing not stated => the 30-day policy applies not derivable"
