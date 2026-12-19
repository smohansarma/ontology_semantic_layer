# 04-encode-rdf-triples-and-iris — Encode instance facts as RDF triples with global IRIs and typed literals, queryable via SPARQL

## Preconditions

- Domain classes, properties, and reused vocabulary terms are chosen.

## Parameters

- `{base-ns}` — Your organization's base namespace IRI. (e.g. `https://store.example/ns#`)
- `{order-prefix}` — IRI prefix for order instances. (e.g. `https://store.example/order/`)

## Actions

1. Define IRI prefixes so every entity, relationship, and reused term has one unambiguous web-style name (short prefixes expand to full IRIs):
   ```turtle
   @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
   @prefix store: <{base-ns}> .
   @prefix order: <{order-prefix}> .
   # Example expansions shown on screen:
   # customer:maria    -> https://store.example/customer/maria
   # store:deliveredOn -> https://store.example/ns#deliveredOn
   # schema:Product    -> https://schema.org/Product
   ```
2. Express every graph edge and attribute as a **subject–predicate–object** triple (a thing, a relationship, and another thing or typed literal value):
   ```turtle
   order:42 store:placedBy customer:maria .
   order:42 store:contains bundle:winter-1 .
   order:42 store:deliveredOn "2026-10-23"^^xsd:date .
   ```
3. Look up facts by name/IRI using **SPARQL**:
   ```sparql
   PREFIX order: <{order-prefix}>
   PREFIX store: <{base-ns}>
   SELECT ?date WHERE { order:42 store:deliveredOn ?date . }
   # answer: "2026-10-23"
   ```

## Success criteria

Every entity and predicate uses a prefixed IRI (never a bare ambiguous label), scalar attributes use typed literals (e.g., `xsd:date`), and a SPARQL `SELECT` returns the expected value.

## Caveats

One IRI always denotes one thing, but two different IRIs from different systems can still refer to the same real-world thing (`[t=21:27]`).

## Evidence

- [t=20:57] ![frame](../references/frames/shot252.jpg) — "order:42 store:placedBy customer:maria; order:42 store:contains bundle:winter-1; order:42 store:deliveredOn "2026-10-23"^^xsd:date"
- [t=21:16] ![frame](../references/frames/shot256.jpg) — "IRIs · short names stand for full IRIs: customer:maria -> https://store.example/customer/maria; store:deliveredOn -> https://store.example/ns#deliveredOn; schema:Product -> https://schema.org/Product"
- [t=21:49] ![frame](../references/frames/shot262.jpg) — "PREFIX order: <https://store.example/order/> PREFIX store: <https://store.example/ns#> SELECT ?date WHERE { order:42 store:deliveredOn ?date . }"
