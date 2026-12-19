# 02-model-graph-hybrid — Draft classes, properties, rules, and data-source links using both top-down and bottom-up passes

## Preconditions

- Target questions and ambiguous terms from step 1 are documented.

## Parameters

- `{source-systems}` — Existing tables, chats, or documents containing domain data. (e.g. `orders table, shipping table, support chats`)

## Actions

1. Define the graph primitives (model = ontology; model + real instances = knowledge graph):
   - **Classes** (kinds of things): e.g., `Customer`, `Order`, `Product`, `Gift card`, and taxonomy chain `Jacket` → `Outerwear` → `Clothing` → `Product`.
   - **Properties** (both relationships and details): e.g., `places`, `contains`, `bought by`, `used on`, plus details like `price`, `size`, and dates `ordered`, `shipped`, `delivered`.
   - **Mappings**: connect graph terms to where the data actually lives (e.g., `ordered` → `Orders system`; `shipped`, `delivered` → `Shipping system`).
2. Run a **top-down** pass (`[t=16:25]`): gather domain experts (who run orders, shipping, returns) to define the classes, relationships, and rules (e.g., `Return within 30 days / counts from: delivery date`).
3. Run a **bottom-up** pass (`[t=16:43]`): inspect existing `{source-systems}`. Optionally use an LLM for a first pass to extract candidate classes and relationships from chats, docs, and tables, then have a human verify every candidate.
4. Meet in the middle: combine expert meaning/rules with reality from the data. Modeling as a graph lets you add new kinds later (e.g., `Gift card`) without migrating fixed table schemas or breaking existing queries (`[t=15:20]`).

## Success criteria

A single reviewed domain graph lists classes, subclass chain(s), relationships, data attributes, business rules, and source-system mappings.

## Caveats

An LLM's bottom-up pass only proposes candidates; always have a human verify them before codifying (`[t=17:09]`).

## Evidence

- [t=15:11] ![frame](../references/frames/shot178.jpg) — "dots + lines = a graph; CLASS · a kind of thing; Customer places Order contains Product"
- [t=16:26] ![frame](../references/frames/shot197.jpg) — "TOP-DOWN: experts define classes, relationships & rules"
- [t=17:09] ![frame](../references/frames/shot205.jpg) — "BOTTOM-UP: extract from chats, docs & tables; LLM · first pass"
