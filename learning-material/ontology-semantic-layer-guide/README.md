# Ontology & Semantic Layer Beginner's Guide

Editable Markdown source and compiled PDF generated from the installed `/ontology-semantic-layer` skill (`/home/mohan/.agents/skills/ontology-semantic-layer/`).

## Source Discipline Notice

- **Primary source:** `/home/mohan/.agents/skills/ontology-semantic-layer/SKILL.md`, all eight files in `steps/`, `provenance.json`, `verification.json`, and 22 inspected reference frames under `references/frames/`.
- **Source talk:** *"Ontologies 101: RDF, OWL, SHACL and the semantic layer"* (`39:10`, slides/talk).
- **Execution status:** No RDF/SPARQL/RDFS/OWL/SHACL engine or SQL database is installed in this environment. All Turtle, SPARQL, SHACL, and SQL blocks in this guide are **specification templates** (statically checked for syntax hygiene, **not** executed against a reasoner, triplestore, validator, or live database).
- **Adaptation labels:** Every newly invented exercise, expanded dataset, or capstone project is explicitly labeled **[Newly Created Adaptation]** to distinguish it from **[Source Skill Material]**.

## Directory Structure

- `00-front-matter.md` — Cover summary, Table of Contents, Prerequisite Learning Map, How to Use This Guide
- `01-introduction-to-ontology.md` — Chapter 1: Introduction to Ontology
- `02-competency-questions.md` — Chapter 2: Competency Questions (Skill Step 01)
- `03-ontology-graph-modelling.md` — Chapter 3: Ontology Graph Modelling (Skill Step 02)
- `04-reusing-shared-vocabularies.md` — Chapter 4: Reusing Shared Vocabularies (Skill Step 03)
- `05-rdf-triples-iris-sparql.md` — Chapter 5: RDF, Triples, IRIs, and SPARQL (Skill Step 04)
- `06-rdfs-and-inference.md` — Chapter 6: RDFS and Inference (Skill Step 05)
- `07-owl-advanced-rules.md` — Chapter 7: OWL and Advanced Ontology Rules (Skill Step 06)
- `08-shacl-validation.md` — Chapter 8: SHACL Validation (Skill Step 07)
- `09-ai-agent-grounding.md` — Chapter 9: AI Agent Grounding with a Semantic Layer (Skill Step 08)
- `10-capstone-project.md` — Small End-to-End Ontology Design Project **[Newly Created Adaptation]**
- `11-hints-and-solutions.md` — Separate Hints (Part A) and Complete Solutions (Part B)
- `12-glossary-and-references.md` — Glossary, External Tool Prerequisites, Skill Coverage Matrix & Uncovered Topics
- `examples/` — Complete standalone `.ttl`, `.rq`, and `.sql` specification files with full `@prefix` declarations
- `assets/diagrams/` — Vector SVG diagrams used in both Markdown and PDF
- `build/build_pdf.py` — Rebuilds `ontology-semantic-layer-guide.pdf` using Python 3 + headless Google Chrome (no extra packages needed)

## Rebuilding the PDF

```bash
python3 build/build_pdf.py
```
