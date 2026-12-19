# Chapter 1 — Introduction to Ontology

**Skill Source:** `SKILL.md` (Core formula & overview), `SKILL.md` Known gaps (summary of video Chapters 1–7, `00:00`–`14:14`), `steps/01-define-competency-questions.md` (`[t=02:32]`, `[t=35:50]`), `steps/02-model-graph-hybrid.md` (`[t=15:11]`), `steps/08-ground-agent-with-semantic-layer.md` (`[t=35:35]`, `[t=37:26]`).

## Learning Objectives

After completing this chapter, you will be able to:

1. Define an **ontology** using the Gruber + Borst formula in plain English.
2. Explain the difference between an **ontology**, a **knowledge graph**, and a **semantic layer**.
3. Describe why modern AI systems (especially multi-agent or multi-team systems) suffer when business words mean different things across systems.
4. Decide whether a project needs a full semantic layer or a simpler alternative such as a renamed column, database view, focused tool, or markdown skill.

---

## 1.1 What Is an Ontology?

**[Source Skill Material]** In `SKILL.md`, the core definition (combining Tom Gruber and Borst) is:

> **An ontology is a formal, explicit specification of a shared conceptualization.**

That sounds academic, so let us break down each word in everyday language:

- **Conceptualization** — Your mental model of what exists in a business domain (for an online store: customers, orders, products, jackets, gift cards, delivery dates, return rules).
- **Shared** — More than one team, app, database, or AI agent agrees on what those concepts mean.
- **Explicit** — Nothing is left as unspoken tribal knowledge inside one engineer's head. Terms, relationships, and rules are written down openly.
- **Formal** — Written in a structured, machine-readable language (like RDF, RDFS, OWL, and SHACL) so software can read, reason over, and check it—not just humans reading a wiki page.

Think of an ontology as the **agreed dictionary plus rulebook** for a domain, written strictly enough that both people and machines agree on what words mean.

---

## 1.2 Why Do We Need Ontologies?

Modern Large Language Models (LLMs) are strong at reading messy human messages—like *"Can I just return the jacket? It fits like a sleeping bag"*—because they are **probabilistic**. They predict likely answers from patterns in language.

The problem begins when a business question depends on **exact definitions and policies**:

- In an e-commerce company's **warehouse system**, `"delivered"` might mean *"the parcel left the building."*
- In the **courier system**, `"delivered"` means *"the parcel arrived at the customer's doorstep."* (`steps/01-define-competency-questions.md`, `[t=02:32]` / `[t=02:37]`).
- Different departments define `"revenue"` differently.
- A `"30-day return window"` could mean 30 days from ordering, shipping, or delivery.

Without an explicit shared model, every dashboard, backend service, and AI agent guesses its own meaning—leading to contradictory answers, silent data errors, and policy bugs. Pairing **probabilistic LLM agents** with **symbolic rules and data validation** is called **neurosymbolic AI** (`SKILL.md`).

> **Scope Note from the Source Skill:** Chapters 1–7 (`00:00`–`14:14`) of the original video cover broader motivation and AI history—Dartmouth AI, Pandemonium, Shakey, expert systems, Cyc, ML/transformers, Aristotle, Porphyry's tree, Linnaeus, Quillian/Collins semantic networks, Gruber's definition, Semantic Web / MCF→RDF, and Google Knowledge Graph. The installed skill **only summarizes those topics conceptually** in `SKILL.md` Known gaps rather than teaching them in depth, so this guide stays faithful to that scope rather than inventing historical chapters.

---

## 1.3 Ontology vs. Knowledge Graph vs. Semantic Layer

Beginners often mix up these three terms. The installed skill gives crisp, practical distinctions (`steps/02-model-graph-hybrid.md`, `steps/08-ground-agent-with-semantic-layer.md`, `references/frames/shot441.jpg`):

| Term | Plain-English Meaning | E-Commerce Store Example |
|---|---|---|
| **Ontology** | The **model / schema / rulebook** alone (kinds of things, relationships, and rules). | `Customer`, `Order`, `Product`, `Jacket → Outerwear → Clothing`, `Return within 30 days from delivery date`. |
| **Knowledge Graph** | The **ontology + real instance facts** connected together as nodes and edges. | All of the above *plus* `order:42`, `customer:maria`, `bundle:winter-1`, `item:42-1`, delivered `"2026-10-23"`. |
| **Semantic Layer** | The **published ontology + mappings** sitting between raw databases and consumers (dashboards, apps, AI agents). | Maps `delivered` → `shipping.delivered_at` once, so every app and AI agent automatically shares the same rule. |

In the source talk's phrase (`steps/08-ground-agent-with-semantic-layer.md`, `[t=37:26]`), a semantic layer creates **"thin agents on a smarter, shared substrate."** When a return policy changes from 30 days to 45 days, you update the semantic layer once instead of hunting through ten separate agent prompts.

---

## 1.4 Where the Semantic Layer Sits

![Semantic Layer Landscape and Complexity Decision](assets/diagrams/01-semantic-layer-landscape.svg)

Look at the two sides of the diagram above:

- **Bottom (Source Systems):** Separate operational databases—like the `Orders system` and the `Shipping system`—each optimized for storing records, not explaining shared business meaning.
- **Middle (Semantic Layer):** Holds **The Ontology** (concepts, hierarchies, rules like `returns: 30 days`) and **Mappings** (e.g., `delivered → shipping.delivered_at`).
- **Top (Consumers):** Dashboards, customer apps, and AI agents all ask questions using the same agreed terms.

---

## 1.5 Real-World Examples Mentioned in the Skill

While our running example throughout this guide is an **e-commerce order and returns system**, the skill (`steps/03-reuse-shared-vocabularies.md`) highlights established real-world ontologies in four domains:

- **Web & E-Commerce (`schema.org`)** — Products, orders, people, and return policies (such as `schema:merchantReturnDays`).
- **Finance (FIBO)** — The Financial Industry Business Ontology, separating loan types, mortgages, and claims.
- **Healthcare (SNOMED)** — Clinical concept codes and hierarchies (e.g., `viral pneumonia → pneumonia → lung disease`).
- **Retail & Supply Chain (GS1)** — Global product identifiers behind barcodes.

---

## 1.6 When Do You Need a Semantic Layer (and When Don't You)?

**[Source Skill Material]** Building a full ontology and semantic layer adds real engineering work. `SKILL.md` and `steps/01-define-competency-questions.md` (`[t=35:50]`) emphasize choosing the **simplest tool that solves the problem**:

| Situation | Recommended Approach |
|---|---|
| One AI agent, one small database, narrow fixed set of questions, no conflicting definitions | A **renamed column**, **SQL database view**, **focused tool**, or **markdown skill instructions** is usually enough. |
| Multiple AI agents, teams, dashboards, or systems sharing the same data with **ambiguous or conflicting definitions** | Build a **shared ontology and semantic layer** so meaning and policy live in one governed place. |

### Common Mistakes to Avoid

- **Over-engineering on day one:** Do not deploy an OWL reasoner and triplestore just to rename one ambiguous column for a single script.
- **Assuming an LLM "just knows" your business definitions:** Words like `delivered` and `revenue` are ambiguous even to smart humans; never rely on an LLM to guess which company policy applies (`[t=02:37]`, `[t=36:21]`).

---

## 1.7 Connection to What Comes Next

Now that you understand *what* an ontology and semantic layer are—and when they are worth building—**Chapter 2** starts the skill's actual 8-step workflow (**Step 01**) by grounding your model in concrete **competency questions** and pinpointing every ambiguous business term.

---

## Exercises — Chapter 1 **[Newly Created Adaptation]**

> Hints and complete solutions are in **Hints & Solutions** (separate sections after the Capstone Project).

**Exercise 1.1 — Simple Solution or Full Semantic Layer?**
Classify each scenario below as **(A) Simpler solution sufficient** (renamed column, view, tool, or markdown skill) or **(B) Full semantic layer justified**, and write one sentence explaining why:
1. A solo developer builds a weekend Slack bot that checks a single PostgreSQL table `daily_signups(date, count)` and answers *"How many signups yesterday?"*
2. A global retailer has a warehouse DB, a courier tracking API, a support chatbot, a refunds agent, and a BI dashboard—all referring to `"delivered"`, `"cancelled"`, and `"returnable"` differently.
3. One internal script queries a single table where `col_d` holds the customer's birth date, and nobody else uses the table.
