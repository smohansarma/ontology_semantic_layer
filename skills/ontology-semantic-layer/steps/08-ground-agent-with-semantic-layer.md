# 08-ground-agent-with-semantic-layer — Wire the LLM agent to the ontology and mappings via the 5-step neurosymbolic grounding loop

## Preconditions

- Ontology (RDF/RDFS/OWL), SHACL shapes, and source-system mappings are published as a shared semantic layer sitting between data systems and consumers (dashboards, apps, AI agents).

## Actions

Route agent questions through the 5-step neurosymbolic grounding loop — *probabilistic reasoning on the inside, logical guardrails on the outside* (`[t=32:10]`–`[t=34:36]`):

1. **Question** — The LLM parses messy natural language (e.g., `"Can I just return the jacket?"` / *"fits like a sleeping bag"*). That is the guessing part.
2. **Tool call** — Instead of answering from memory or raw table names, the LLM calls a tool that speaks the ontology's language:
   ```
   returnWindow(item: item:42-1, order: order:42)
   # typed: Jacket
   ```
3. **Ontology (reasoner)** — The reasoner resolves class inheritance and containment chains (`order 42 → winter bundle → item 42-1` via transitive `contains`; `item 42-1` is `Clothing` via `rdfs:subClassOf`), identifying the rule: `Return within 30 days / counts from: delivery date`.
4. **Mappings → deterministic query** — The semantic layer maps ontology terms to the authoritative physical column (`delivered` → courier system → `shipping.delivered_at`, not warehouse system) and deterministically generates and executes the query:
   ```sql
   SELECT s.delivered_at
   FROM orders o
   JOIN shipping s ON s.order_id = o.order_id
   WHERE o.order_id = 42;
   -- -> delivered_at = 2026-10-23
   ```
5. **Answer with receipt** — The agent computes the result and returns an auditable provenance chain (**not** chain-of-thought rationalization) citing rule, dates, tables, and answer:
   ```
   RECEIPT
   rule    Clothing · 30 days
   dates   delivered 25 days ago
   tables  orders, shipping
   answer  5 days left
   ```
Publish the ontology + mappings once as the **semantic layer** (`[t=35:34]`) so policy updates apply across every agent automatically (*"thin agents on a smarter, shared substrate"*, `[t=37:26]`).

## Success criteria

Each agent answer cites the originating ontology rule, derived/queried date or value, deterministic query tables, and final calculation.

## Caveats

Grounding does not eliminate all LLM errors (for instance, the model could still select the wrong order ID), so keep validation and guardrails around tool arguments (`[t=34:27]`).

## Evidence

- [t=33:36] ![frame](../references/frames/shot420.jpg) — "STEP 1 QUESTION; STEP 2 TOOL CALL returnWindow(item: item:42-1, order: order:42); STEP 3 ONTOLOGY reasoner; STEP 4 MAPPINGS shipping.delivered_at; SELECT s.delivered_at FROM orders o JOIN shipping s ON s.order_id = o.order_id WHERE o.order_id = 42; RECEIPT: rule Clothing · 30 days, dates delivered 25 days ago, tables orders, shipping, answer 5 days left"
- [t=35:35] ![frame](../references/frames/shot441.jpg) — "THE ONTOLOGY + MAPPINGS (delivered -> shipping.delivered_at) sitting between systems and dashboards, apps, AI agents"
