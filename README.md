# Ontology Semantic Layer

An AI Agent Skill and beginner-friendly learning resource for designing, modelling, validating, and integrating ontology-based semantic layers into AI applications.

## Overview

This project contains two main resources:

1. **Ontology Semantic Layer Skill** – A structured workflow that guides AI coding agents through ontology design, RDF, RDFS, OWL, SHACL, and AI agent grounding.
2. **Learning Material** – A beginner-friendly tutorial with explanations, practical examples, diagrams, exercises, and a capstone project.

The Skill was generated using [video-to-skill](https://github.com/brenoepics/video-to-skill) from the video:

**Ontologies 101: RDF, OWL, SHACL and the semantic layer**

## Repository Structure

```text
ontology_semantic_layer/
├── skills/
│   └── ontology-semantic-layer/
│       ├── SKILL.md
│       ├── steps/
│       ├── references/
│       ├── provenance.json
│       └── verification.json
│
└── learning-material/
    └── ontology-semantic-layer-guide/
        ├── ontology-semantic-layer-guide.pdf
        ├── README.md
        ├── 00-front-matter.md
        ├── 01-introduction-to-ontology.md
        ├── ...
        ├── examples/
        ├── assets/
        └── build/
```

## Ontology Skill: Eight Steps

| Step | Topic |
|---|---|
| 01 | Define Competency Questions |
| 02 | Model the Ontology Graph |
| 03 | Reuse Shared Vocabularies |
| 04 | Encode RDF Triples and IRIs |
| 05 | Add RDFS Classes and Inference |
| 06 | Add OWL Axioms |
| 07 | Validate Data with SHACL |
| 08 | Ground AI Agents with a Semantic Layer |

## Learning Material

The learning guide includes:

- Introduction to Ontology
- Competency Questions
- Ontology Graph Modelling
- Shared Vocabularies
- RDF, Triples, IRIs, and SPARQL
- RDFS and Inference
- OWL Advanced Rules
- SHACL Validation
- AI Agent Grounding
- Warranty and Returns Capstone Project
- Hints, Solutions, Glossary, and References

### Download the Guide

[Ontology Semantic Layer Guide (PDF)](learning-material/ontology-semantic-layer-guide/ontology-semantic-layer-guide.pdf)

The Markdown chapters and practical examples are also available in the learning-material directory.

## Installation

The Skill is compatible with agent environments that support the Agent Skills format.

For the local universal installation used during development:

```bash
vts-extract install --package \
  ./skills/ontology-semantic-layer \
  --yes
```

Alternatively, copy the Skill directory into the appropriate skills directory supported by your AI agent.

## Technical Stack and Concepts

- RDF and Turtle
- RDFS
- OWL
- SHACL
- SPARQL
- SQL mappings
- AI Agent Grounding
- Semantic Knowledge Graphs

## Verification Status

The generated Skill contains eight workflow steps. At the time of publication, all eight are marked unverifiable (0/8 passed).

The learning guide's examples passed static syntax and formatting checks, but they have not been executed against dedicated RDF, OWL, or SHACL engines.

Refer to `verification.json` and the learning guide for details and limitations.

## Project Purpose

The goal is to understand how structured business knowledge can help AI agents interpret relationships, reason over domain concepts, validate data, and retrieve relevant information from different systems.

This repository is both a reusable AI Skill and a learning resource for developers exploring semantic technologies.

## Acknowledgements

- Original educational source: Ontologies 101: RDF, OWL, SHACL and the semantic layer.
- Skill generation workflow: [video-to-skill](https://github.com/brenoepics/video-to-skill).

## License

Licensing information for the generated Skill and source-derived learning material has not yet been established. See the original source and its licensing terms before reuse or redistribution.
