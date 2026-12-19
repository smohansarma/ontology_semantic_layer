---
name: ontology-semantic-layer
description: "Design, encode, validate, and ground AI agents on a shared ontology and semantic layer using RDF triples/IRIs, RDFS hierarchies and domain/range, OWL axioms (disjoint, inverse, transitive, functional, sameAs caveats), SHACL shapes, and deterministic SQL mappings. Use when designing a business ontology, building a knowledge graph or semantic layer, writing RDF/RDFS/OWL/SHACL Turtle, debugging owl:sameAs merges, or grounding LLM agents with auditable provenance receipts."
license: "Unspecified; the source video's terms apply (see provenance.json)"
compatibility: "Conceptual and specification workflow for W3C standards (RDF, RDFS, SPARQL, OWL, SHACL) and SQL mappings. Executing queries, reasoning, or validation requires a compatible RDF/SPARQL/OWL/SHACL engine (not installed in the source video)."
metadata:
  video-to-skill/version: "0.5.0"
  video-to-skill/source-sha256: "c1d0e418432051dea0e036d1fd9cf3e42bbaaf69350625b97da8ccd1a9be9ba3"
  video-to-skill/verified-steps: "0/8"
---

<!-- verification-badge -->
> 🟡 **Partially verified** — no executed step failed: 0 passed, 0 skipped by safety policy, 8 unverifiable in a sandbox. Unverifiable-by-execution (0 passed, 0 failed, 0 skipped, 8 unverifiable): conceptual and specification-template workflow with no shipped scripts, no executable tools on per-step allowlists, and no machine postconditions; no secrets or prompt injection found.. Details: [verification.json](verification.json).
<!-- /verification-badge -->

# Ontology & Semantic Layer Design (RDF, RDFS, OWL, SHACL)

Build a formal, shared semantic layer that pairs probabilistic LLM agents with symbolic rules and data validation (neurosymbolic AI). This workflow distills the exact modeling method, W3C stack (RDF, RDFS, OWL, SHACL), and 5-step agent grounding loop demonstrated in **Ontologies 101: RDF, OWL, SHACL and the semantic layer** (`39:10`, slides/talk with guest commentary from Steve Ash and R.V. Guha).

Core formula (Tom Gruber + Borst): an ontology is a **formal, explicit specification of a shared conceptualization** — written down clearly enough that both people and machines agree on what words mean. Reserve a full semantic layer for multi-agent or enterprise settings with shared, ambiguous terms (e.g., two systems defining `delivered` differently); for a single agent and narrow question set, a renamed column, database view, tool, or markdown skill may suffice (`[t=35:50]`).

Learned from: "Ontologies 101: RDF, OWL, SHACL and the semantic layer" (https://youtu.be/lbFjTa9NO3A?si=S6XcjSFKONceam2W, 2350s, genre: slides).

## Steps

Load a step file from `steps/` when performing it; each cites its video evidence.

- [01-define-competency-questions](steps/01-define-competency-questions.md): Frame the ontology around concrete questions the agent must answer and pinpoint ambiguous terms
- [02-model-graph-hybrid](steps/02-model-graph-hybrid.md): Draft classes, properties, rules, and data-source links using both top-down and bottom-up passes
- [03-reuse-shared-vocabularies](steps/03-reuse-shared-vocabularies.md): Map domain terms to established shared vocabularies instead of inventing duplicates
- [04-encode-rdf-triples-and-iris](steps/04-encode-rdf-triples-and-iris.md): Encode instance facts as RDF triples with global IRIs and typed literals, queryable via SPARQL
- [05-add-rdfs-classes-and-inference](steps/05-add-rdfs-classes-and-inference.md): Add RDFS subclass hierarchies and domain/range rules so a reasoner can infer implicit types
- [06-add-owl-axioms-and-guard-sameas](steps/06-add-owl-axioms-and-guard-sameas.md): Fill RDFS's four expressiveness gaps with OWL axioms while guarding against owl:sameAs merges
- [07-validate-data-with-shacl](steps/07-validate-data-with-shacl.md): Author SHACL shapes to validate stored data under a closed-world assumption and inspect violations
- [08-ground-agent-with-semantic-layer](steps/08-ground-agent-with-semantic-layer.md): Wire the LLM agent to the ontology and mappings via the 5-step neurosymbolic grounding loop

## On-screen artifacts

- `schema:merchantReturnDays` [t=19:33]
- `@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .` [t=20:57]
- `order:42 store:deliveredOn "2026-10-23"^^xsd:date` [t=20:57]
- `PREFIX order: <https://store.example/order/> PREFIX store: <https://store.example/ns#> SELECT ?date WHERE { order:42 store:deliveredOn ?date . }` [t=21:49]
- `store:Jacket rdfs:subClassOf store:Outerwear .` [t=23:38]
- `store:placedBy rdfs:domain store:Order . store:placedBy rdfs:range store:Customer .` [t=23:50]
- `store:Jacket owl:disjointWith store:Shoes .` [t=26:12]
- `store:places owl:inverseOf store:placedBy .` [t=26:31]
- `store:contains a owl:TransitiveProperty .` [t=26:46]
- `store:placedBy a owl:FunctionalProperty .` [t=26:56]
- `customer:maria owl:sameAs import:sam .` [t=27:36]
- `customer:maria owl:differentFrom import:sam` [t=27:50]
- `store:OrderShape a sh:NodeShape ; sh:targetClass store:Order ; sh:property store:OrderCustomerShape , [ sh:path store:deliveredOn ; sh:maxCount 1 ; sh:datatype xsd:date ] .` [t=28:42]
- `store:OrderCustomerShape a sh:PropertyShape ; sh:path store:placedBy ; sh:minCount 1 ; sh:maxCount 1 ; sh:class store:Customer .` [t=28:42]
- `sh:focusNode order:45 ; sh:resultPath store:placedBy ; sh:value giftcard:GC-7781 ; sh:sourceShape store:OrderCustomerShape` [t=29:22]
- `returnWindow(item: item:42-1, order: order:42)` [t=33:36]
- `SELECT s.delivered_at FROM orders o JOIN shipping s ON s.order_id = o.order_id WHERE o.order_id = 42;` [t=33:36]

## Known gaps

- Chapters 1–7 (00:00–14:14) cover motivation, history (Dartmouth AI, Pandemonium, Shakey, expert systems, Cyc, ML/transformers, Aristotle, Porphyry's tree, Linnaeus, Quillian/Collins semantic networks, Gruber's definition, Semantic Web/MCF->RDF, Google Knowledge Graph) and are summarized conceptually rather than turned into steps.
- Only 22 representative keyframes out of 483 timeline segments were visually inspected (selected from the technical chapters 8–18); the speaker's creator captions (`transcript_source: creator-captions`) covered the full 39:10 talk.
- The video intentionally skips the underlying formal logic (Description Logic) of OWL (`[t=30:47]`), and does not demonstrate running a live triplestore, OWL reasoner, or SHACL validator CLI — so those steps provide specification templates rather than runnable scripts.
- Minor detail check: the on-screen SQL join condition is partially scrolled in `shot419.jpg` (`ON s.order_id = `) and fully visible in `shot420.jpg` (`ON s.order_id = o.order_id`).
- No local OCR engine on Linux; all on-screen Turtle/SPARQL/SHACL/SQL strings were read directly from keyframe pixels.
