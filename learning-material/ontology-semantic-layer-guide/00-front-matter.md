# Ontology & Semantic Layer: A Beginner's Guide

**From Ambiguous Business Words to Grounded AI Agents using RDF, RDFS, OWL, SHACL, and Deterministic SQL Mappings**

> **Primary Source:** Installed `/ontology-semantic-layer` skill (`video-to-skill/version: 0.5.0`, distilled from *"Ontologies 101: RDF, OWL, SHACL and the semantic layer"*, `39:10`, guest commentary from Steve Ash and R.V. Guha).
> **Skill Verification Status:** `0/8` steps machine-executed in `verification.json` (*partially verified / unverifiable-by-execution*). All Turtle, SPARQL, SHACL, and SQL examples in this guide are **specification templates**, not live query outputs.

---

## How to Use This Guide

This tutorial teaches the exact **8-step workflow** defined in the installed `/ontology-semantic-layer` skill, wrapped in a beginner-friendly 9-chapter narrative plus a small hands-on capstone project. Every chapter uses the same continuous **e-commerce order and returns management system** (Maria's winter-bundle order `order:42`, jacket `item:42-1`, gift card `giftcard:GC-7781`, and duplicate import record `import:sam`) so you can watch a single business problem evolve from plain English into a formal, agent-ready semantic layer.

Look for these source badges throughout the guide:

| Badge | Meaning |
|---|---|
| **[Source Skill Material]** | Directly drawn from `SKILL.md`, `steps/01..08`, `provenance.json`, or inspected reference frames. |
| **[Newly Created Adaptation]** | Extra practice exercise, expanded Turtle test fixture, or capstone scenario added for learning. |
| **[Specification Only — Not Executed]** | Valid W3C/SQL syntax template that has **not** been run through a live triplestore, reasoner, SHACL validator, or database in this environment. |

---

## Table of Contents

- **Front Matter** — How to Use This Guide & Prerequisite Learning Map
- **Chapter 1** — Introduction to Ontology
- **Chapter 2** — Competency Questions *(Skill Step 01)*
- **Chapter 3** — Ontology Graph Modelling *(Skill Step 02)*
- **Chapter 4** — Reusing Shared Vocabularies *(Skill Step 03)*
- **Chapter 5** — RDF, Triples, IRIs, and SPARQL *(Skill Step 04)*
- **Chapter 6** — RDFS and Inference *(Skill Step 05)*
- **Chapter 7** — OWL and Advanced Ontology Rules *(Skill Step 06)*
- **Chapter 8** — SHACL Validation *(Skill Step 07)*
- **Chapter 9** — AI Agent Grounding with a Semantic Layer *(Skill Step 08)*
- **Capstone Project** — End-to-End Design: Online Store Warranty & Returns **[Newly Created Adaptation]**
- **Hints & Solutions** — Part A: Hints · Part B: Complete Solutions
- **Glossary & References** — Key Terms, External Tool Prerequisites, Skill Coverage Matrix & Uncovered Topics

---

## Prerequisite Learning Map

You do **not** need prior knowledge of formal logic or semantic web databases to read this guide. Familiarity with basic tables/SQL and JSON-like key-value thinking is helpful for Chapters 3, 5, and 9. Follow the chapters in order—each layer depends on the decisions made in the previous one:

![Prerequisite and W3C Stack Learning Map](assets/diagrams/10-prerequisite-map.svg)

| Phase | Chapters | Skill Steps | What You Gain |
|---|---|---|---|
| **Orientation** | Chapter 1 | `SKILL.md` overview | Why shared meaning matters; when *not* to build a full semantic layer |
| **Design Before Syntax** | Chapters 2–4 | Steps `01`–`03` | Clear target questions, hybrid domain graph, reused standards (`schema.org`, etc.) |
| **W3C Semantic Stack** | Chapters 5–8 | Steps `04`–`07` | RDF triples/SPARQL → RDFS inference → OWL axioms → SHACL validation |
| **Runtime AI Grounding** | Chapter 9 | Step `08` | Connecting LLM agents to ontologies, deterministic SQL, and receipts |
| **Practice** | Capstone + Hints/Solutions | Full loop `01`–`08` | Apply the entire workflow end to end on a fresh scenario |

> **Skill Mapping Note:** The skill's `provenance.json` models Steps `01` through `08` as a linear sequence (`START → 01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → END`). In real projects, you will often iterate between steps—for example, discovering a new ambiguous term while mapping SQL columns or adjusting OWL axioms after reviewing SHACL errors.
