# Glossary, Prerequisites & Source Reference

## Glossary of Key Terms

| Term | Plain-English Definition | First Introduced |
|---|---|---|
| **Axiom** | A formal logical rule in OWL (e.g., disjointness, inverse, transitivity, functional property). | Ch. 7 |
| **Class** | A kind or category of thing (e.g., `Customer`, `Order`, `Jacket`). | Ch. 3 |
| **Closed-World Assumption** | Missing data is treated as a violation/false (*SHACL*). | Ch. 8 |
| **Competency Question** | A concrete question the finished ontology/system must answer accurately. | Ch. 2 |
| **Domain (`rdfs:domain`)** | Declares the inferred class of the **subject** (left side) of a property. | Ch. 6 |
| **Disjoint Classes (`owl:disjointWith`)** | Two classes that can share no instances (e.g., `Jacket` and `Shoes`). | Ch. 7 |
| **Functional Property (`owl:FunctionalProperty`)** | A property allowing at most one target entity per subject. | Ch. 7 |
| **Inference / Reasoner** | Software that deduces new unstated triples from existing facts and RDFS/OWL rules. | Ch. 6 |
| **Instance** | One specific real-world entity belonging to a class (e.g., `order:42`, `customer:maria`). | Ch. 3 |
| **Inverse Property (`owl:inverseOf`)** | Two properties expressing opposite directions of the same link (`places` ↔ `placedBy`). | Ch. 7 |
| **IRI** | Internationalized Resource Identifier — a globally unique web-style name (e.g., `https://store.example/customer/maria`). | Ch. 5 |
| **Knowledge Graph** | An ontology combined with real instance facts connected as nodes and edges. | Ch. 1 / Ch. 3 |
| **Literal (Typed)** | A raw data value with an attached datatype (e.g., `"2026-10-23"^^xsd:date`). | Ch. 5 |
| **Namespace / Prefix** | A short alias (like `store:`) representing a long base IRI. | Ch. 5 |
| **Neurosymbolic AI** | Pairing probabilistic neural systems (LLMs) with symbolic rules and validation. | Ch. 1 / Ch. 9 |
| **No Unique Name Assumption** | OWL's rule that two different IRIs might denote the same real-world thing. | Ch. 7 |
| **Ontology** | A formal, explicit specification of a shared conceptualization (Gruber + Borst). | Ch. 1 |
| **Open-World Assumption** | Missing isn't false; it just hasn't been said yet (*OWL*). | Ch. 7 |
| **`owl:differentFrom`** | Explicitly states two IRIs represent distinct real-world individuals. | Ch. 7 |
| **`owl:sameAs`** | States (or infers) two IRIs denote the exact same real-world entity. | Ch. 7 |
| **Property** | A relationship connecting two things or an attribute attaching a value to a thing. | Ch. 3 |
| **Provenance Receipt** | Structured citation of rule, dates, tables, and answer produced by grounded execution. | Ch. 9 |
| **Range (`rdfs:range`)** | Declares the inferred class of the **object** (right side) of a property. | Ch. 6 |
| **RDF** | Resource Description Framework — W3C standard representing facts as subject–predicate–object triples. | Ch. 5 |
| **RDFS** | RDF Schema — lightweight W3C layer for `subClassOf`, `domain`, and `range`. | Ch. 6 |
| **Semantic Layer** | Published ontology + physical source mappings sitting between databases and consumers. | Ch. 1 / Ch. 9 |
| **SHACL** | Shapes Constraint Language — W3C standard for closed-world RDF validation. | Ch. 8 |
| **Shared Vocabulary** | Publicly maintained term set (e.g., `schema.org`, FIBO, SNOMED, GS1). | Ch. 4 |
| **SPARQL** | W3C query language for matching patterns in RDF graphs (pronounced *"sparkle"*). | Ch. 5 |
| **Transitive Property (`owl:TransitiveProperty`)** | A property where `A → B` and `B → C` implies `A → C`. | Ch. 7 |
| **Triple** | One RDF fact: `subject predicate object .` | Ch. 5 |
| **Turtle** | Human-readable text syntax for writing RDF, RDFS, OWL, and SHACL triples. | Ch. 5 |

---

## External Software Prerequisites *(Not Included in This Skill)*

As stated in `SKILL.md` (`compatibility`), the installed skill provides **conceptual guidance and specification templates only**—it ships zero scripts and zero engines. To execute the `.ttl`, `.rq`, and `.sql` files in `examples/`, install compatible external tools:

| Layer / Guide Chapter | Capability Required | Ecosystem Examples *(external — NOT prescribed by Skill)* |
|---|---|---|
| **RDF & SPARQL** (Ch. 5) | Turtle parser, RDF graph store, SPARQL 1.1 engine | RDFLib (Python), Apache Jena / Fuseki, GraphDB, Oxigraph |
| **RDFS Inference** (Ch. 6) | RDFS entailment reasoner | Apache Jena RDFS reasoner, OWL-RL (Python) |
| **OWL Reasoning** (Ch. 7) | OWL 2 reasoner handling disjoint, inverse, transitive, functional, `sameAs`/`differentFrom` | HermiT, Pellet / Openllet, GraphDB OWL profiles, OWL-RL |
| **SHACL Validation** (Ch. 8) | SHACL Core validator emitting validation reports | `pySHACL`, Apache Jena SHACL, TopBraid SHACL |
| **SQL & Grounding Loop** (Ch. 9) | Relational DB (`orders`, `shipping`), mapping layer (e.g., R2RML / OBDA / app code), LLM tool-calling harness | PostgreSQL / SQLite + your preferred Python/TS agent framework |

---

## Installed Skill Coverage Matrix

| Skill Step File | Covered In | Key Artifacts Preserved | Verification in `verification.json` |
|---|---|---|---|
| `SKILL.md` (overview & formula) | Ch. 1 | Gruber + Borst formula, neurosymbolic framing, complexity threshold | N/A (overview) |
| `01-define-competency-questions.md` | Ch. 2 | `"Can I still return this?"`, `delivered`, `30 days`, `revenue` | `unverifiable` |
| `02-model-graph-hybrid.md` | Ch. 3 | Top-down + bottom-up, LLM first pass, `Gift card`, source links | `unverifiable` |
| `03-reuse-shared-vocabularies.md` | Ch. 4 | `schema.org`, FIBO, SNOMED, GS1, `schema:merchantReturnDays`, `Jacket ⊂ Clothing` gap | `unverifiable` |
| `04-encode-rdf-triples-and-iris.md` | Ch. 5 | Triples, IRIs, `^^xsd:date`, Linnaeus callback, SPARQL `SELECT` | `unverifiable` |
| `05-add-rdfs-classes-and-inference.md` | Ch. 6 | `rdfs:subClassOf`, `rdfs:domain`, `rdfs:range`, `giftcard:GC-7781` trap | `unverifiable` |
| `06-add-owl-axioms-and-guard-sameas.md` | Ch. 7 | `disjointWith`, `inverseOf`, `TransitiveProperty`, `FunctionalProperty`, `owl:sameAs`, `owl:differentFrom`, OWA, no UNA | `unverifiable` |
| `07-validate-data-with-shacl.md` | Ch. 8 | `OrderShape`, `OrderCustomerShape`, `minCount`/`maxCount`/`datatype`/`class`, 4 violations, report fields | `unverifiable` |
| `08-ground-agent-with-semantic-layer.md` | Ch. 9 | 5-step loop, `returnWindow`, SQL join, `RECEIPT`, semantic layer diagram | `unverifiable` |

---

## Topics That Cannot Be Fully Explained from the Skill Alone

To stay honest and avoid inventing capabilities, these topics lie **beyond what the installed skill covers**:

1. **OWL Description Logic (formal math):** Intentionally skipped in the source talk (`[t=30:47]`).
2. **History chapters (video Chapters 1–7, `00:00`–`14:14`):** Only briefly summarized in `SKILL.md` Known gaps (Dartmouth AI, Pandemonium, Shakey, expert systems, Cyc, transformers, Aristotle, Porphyry's tree, Linnaeus, Quillian/Collins, MCF→RDF, Google Knowledge Graph).
3. **Production tooling & operations:** No CLI commands, triplestore tuning, SPARQL `CONSTRUCT`/`UPDATE`, OWL profiles (`EL`/`QL`/`RL`), ontology versioning/CI, or benchmark guidance.
4. **Formal mapping & DDL contracts:** Step 08 illustrates a single SQL query and receipt format without providing table DDL, R2RML/OBDA mapping syntax, tool JSON schemas, or authentication/authorization code.
5. **Deep dives into FIBO, SNOMED, and GS1:** Named and summarized in one sentence each in Step 03—no real identifiers or modeling examples appear in the skill.
6. **Live execution results:** All `0/8` steps are marked `unverifiable` in `verification.json`—no live SPARQL queries, reasoners, or SHACL validators were run when creating the skill or this guide.
7. **Minor source artifact gaps noticed during inspection:** `shot419.jpg` is mentioned in `SKILL.md` Known gaps but absent from `references/frames/`; Step 01 cites `shot178.jpg` and `shot197.jpg` even though those images depict Step 02 slides; `license` is `null` in `provenance.json`.
