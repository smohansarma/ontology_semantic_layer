# Capstone Project — Online Store Warranty & Returns Semantic Layer

> **[Newly Created Adaptation]** This small end-to-end design project applies the installed `/ontology-semantic-layer` skill's **8-step workflow** to an extension of our e-commerce domain (**Electronics Warranty Claims**). It is **not** from the source video, and all Turtle/SPARQL/SHACL/SQL outputs are **specification templates** (not executed here).

## Project Brief

Your online store now sells **electronics** (such as wireless headphones inside starter kits) alongside clothing. Three systems touch warranty eligibility:
- `orders` table (`order_id`, `customer_iri`, `purchased_at`)
- `shipping` table (`order_id`, `delivered_at`, `warehouse_dispatched_at`)
- `warranty_support` chats and docs

Two conflicting definitions already cause support errors:
- Some agents count the **12-month warranty** from `purchased_at` (Orders system).
- Policy experts state it counts from **courier doorstep delivery** (`shipping.delivered_at`).
- A **kit/bundle** can contain a gadget (e.g., `order:101 → bundle:audio-kit → item:101-1`).

Multiple agents, dashboards, and support tools share this data.

---

## Your 8-Step Deliverables

Complete each deliverable in order before checking **Hints & Solutions**:

1. **Step 01 (Ch. 2) — Competency Questions & Scope**
   - Write **2 competency questions** the warranty agent must answer.
   - Disambiguate `"delivered"` and `"warranty start date"`.
   - Justify briefly why a shared semantic layer is appropriate here.

2. **Step 02 (Ch. 3) — Hybrid Domain Graph**
   - List your core **classes**, one **3-level subclass chain** (e.g., `Headphones → AudioDevice → Electronics → Product`), **properties**, **rule**, and **source-system mappings**.
   - Note one step you would verify with a human after an LLM bottom-up scan of support chats.

3. **Step 03 (Ch. 4) — Reuse Shared Vocabularies**
   - Identify at least one concept to reuse from `schema.org` (hint: products) and state one local hierarchy/rule that `schema.org` alone will not derive for you.

4. **Step 04 (Ch. 5) — Complete RDF Facts + SPARQL Query**
   - Write a **complete Turtle file** (all `@prefix` lines included) encoding `order:101`, `customer:priya`, `bundle:audio-kit`, `item:101-1` (typed as `store:Headphones`), and delivery date `"2026-06-15"^^xsd:date`.
   - Write a **complete SPARQL `SELECT`** query fetching the delivery date of `order:101`.

5. **Step 05 (Ch. 6) — RDFS Inference Rules**
   - Write complete RDFS Turtle triples declaring the `Headphones → AudioDevice → Electronics → Product` chain plus `rdfs:domain`/`rdfs:range` for `store:placedBy`.
   - List what types an RDFS reasoner would infer for `item:101-1`.

6. **Step 06 (Ch. 7) — OWL Axioms & `owl:sameAs` Guard**
   - Add: (a) a `disjointWith` rule separating `store:Electronics` and `store:Clothing`, (b) `store:contains a owl:TransitiveProperty`, and (c) explain how `store:placedBy a owl:FunctionalProperty` behaves if `order:101` accidentally receives both `customer:priya` and `import:priya_legacy`. State how to guard against silent merging.

7. **Step 07 (Ch. 8) — SHACL Validation Shape**
   - Write a complete SHACL `NodeShape` for `store:WarrantyClaim` requiring **exactly 1** `store:forItem` (class `store:Electronics`) and **at most 1** `store:claimDate` (`xsd:date`).

8. **Step 08 (Ch. 9) — 5-Step Agent Grounding Trace**
   - Trace *"Is my headphones warranty still active?"* for `order:101` / `item:101-1` (assuming 6 months elapsed since delivery): Question → Tool Call → Reasoner → Deterministic SQL → `RECEIPT`.

---

## Self-Check Rubric

- Every Turtle and SPARQL block declares **all** prefixes it uses.
- `owl:sameAs` risk and Open World vs. Closed World are handled explicitly.
- Source mappings point unambiguously to `shipping.delivered_at`.
- No code is described as executed unless actually run in an external RDF/OWL/SHACL/SQL engine.
