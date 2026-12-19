# Chapter 3 — Ontology Graph Modelling

**Skill Step:** `02-model-graph-hybrid` ([02-model-graph-hybrid.md](file:///home/mohan/.agents/skills/ontology-semantic-layer/steps/02-model-graph-hybrid.md))
**Video Evidence Cited in Skill:** `[t=15:11]` (`shot178.jpg`), `[t=15:20]`, `[t=16:25]`–`[t=16:26]` (`shot197.jpg`), `[t=16:43]`, `[t=17:09]` (`shot205.jpg`)

## Learning Objectives

After completing this chapter, you will be able to:

1. Distinguish **classes**, **properties** (relationships and attributes), **instances**, and **source-system mappings** in a domain graph.
2. Combine **top-down** (expert-driven) and **bottom-up** (data-driven) passes to draft a realistic ontology.
3. Explain why LLMs should only propose *first-pass candidates* during bottom-up modeling and never replace human verification.
4. Explain the flexibility advantage of graph modeling over rigid relational table schemas when new concepts arrive (like `Gift card`).

---

## 3.1 Graph Primitives: Dots + Lines = A Graph

**[Source Skill Material]** Step 02 boils ontology modeling down to its simplest visual building blocks (`shot178.jpg`: *"dots + lines = a graph"*):

| Primitive | Meaning | E-Commerce Example (`shot178.jpg`, `shot197.jpg`, `shot205.jpg`) |
|---|---|---|
| **Class** | A **kind of thing** (category / node type). | `Customer`, `Order`, `Product`, `Gift card`, plus the taxonomy chain `Jacket → Outerwear → Clothing → Product`. |
| **Relationship (Object Property)** | A directed line connecting two things. | `places` (Customer → Order), `contains` (Order → Product), `bought by` (Gift card → Customer), `used on` (Gift card → Order). |
| **Detail / Attribute (Datatype Property)** | A descriptive value attached to a thing. | `price`, `size` (on Product); dates `ordered`, `shipped`, `delivered` (on Order). |
| **Instance** | One specific real-world item belonging to a class. | *Maria* (a `Customer`), *Order 42* (an `Order`), *Jacket 42-1* (a `Jacket`). |
| **Mapping** | A link tying a graph term to the physical system storing it. | `ordered` → `Orders system`; `shipped`, `delivered` → `Shipping system`. |

Remember the distinction from Chapter 1:
- **Model (classes + properties + rules)** = **Ontology**
- **Model + real instances** = **Knowledge Graph**

### Why Model as a Graph?

Adding a new kind of thing—such as `Gift card`—to a rigid relational database often requires schema migrations, new foreign-key columns, or risky table joins that break existing queries. In a graph (`[t=15:20]`), you simply add a new node (`Gift card`) and connect it with new edges (`bought by`, `used on`) without breaking existing `Customer → places → Order → contains → Product` paths.

---

## 3.2 Hybrid Modelling: Top-Down Meets Bottom-Up

Real organizations rarely succeed with only one modeling direction. Step 02 recommends a **hybrid pass**—meeting in the middle between business experts and real data:

![Hybrid Top-Down and Bottom-Up E-Commerce Domain Graph](assets/diagrams/03-domain-graph-hybrid.svg)

### Pass 1: Top-Down (`[t=16:25]`, `shot197.jpg`)
Gather domain experts—the people who run orders, shipping, and returns—to define:
- Core **classes** and subclass hierarchies (`Jacket → Outerwear → Clothing → Product`)
- Key **relationships** (`places`, `contains`, `bought by`, `used on`)
- Authoritative **business rules** (`Return within 30 days / counts from: delivery date`)

*Strength:* Captures true business intent and policy rules.
*Risk alone:* Can drift into an idealized "ivory tower" model that ignores messy columns in actual databases.

### Pass 2: Bottom-Up (`[t=16:43]`, `shot205.jpg`)
Inspect existing `{source-systems}`: database tables (`orders table`, `shipping table`), support chats (`"Can I still return my jacket?"`, `"My order: delivery date?"`), and internal docs.
- You may optionally use an **LLM as a first pass** to scan chats, docs, and table schemas and extract *candidate* classes and relationships.
- **Mandatory guardrail (`[t=17:09]`):** Have a **human domain expert verify every LLM-proposed candidate** before codifying it.

*Strength:* Grounded in reality—surfaces real edge cases like gift cards or missing delivery timestamps.
*Risk alone:* Mirrors legacy database quirks and temporary hacks instead of clean business meaning.

### Meet in the Middle
Combine expert meaning and policy rules (top-down) with the actual structures and data sources in production (bottom-up).

---

## 3.3 Mapping Business Concepts to Database Sources

A domain graph becomes practically useful when every key property points to the authoritative system that stores it (`shot197.jpg`, `shot205.jpg`):

| Graph Term | Category | Authoritative Source System | Note from Step 01 |
|---|---|---|---|
| `ordered` | Date attribute on `Order` | `Orders system` (`orders` table) | Date the order was placed |
| `shipped` | Date attribute on `Order` | `Shipping system` (`shipping` table) | Date the parcel left the warehouse |
| `delivered` | Date attribute on `Order` | `Shipping system` (`shipping` table) | Authoritative doorstep delivery date—not warehouse dispatch |

*(In Chapter 9, you will see `delivered` mapped all the way down to the physical column `shipping.delivered_at`.)*

---

## 3.4 Common Mistakes and Limitations

- **Blindly accepting LLM bottom-up drafts:** An LLM scanning chat logs might invent duplicate classes (e.g., `Coat`, `Jacket`, `Parka` as unrelated top-level things) or mistake a customer complaint phrase for a policy rule. Always review with humans (`[t=17:09]`).
- **Confusing classes with instances:** `Order` is a **class** (a kind of thing). `order:42` is an **instance** (one specific order). Mixing them makes rules harder to apply cleanly.
- **Skipping source-system mappings:** A pretty whiteboard diagram that doesn't record *which system owns `delivered`* forces developers to guess again during implementation.

### Connection to Previous Chapters

In **Chapter 2 (Step 01)**, we wrote down `"Can I still return this?"` and disambiguated `delivered`. In **Chapter 3 (Step 02)**, we drafted the classes, hierarchy (`Jacket → Outerwear → Clothing → Product`), relationships, rules, and source links needed to answer it. Next, **Chapter 4 (Step 03)** checks which of those terms already exist in **shared vocabularies** before we invent our own names.

---

## Exercises — Chapter 3 **[Newly Created Adaptation]**

**Exercise 3.1 — Extend the Domain Graph**
Add **Returns & Refunds** to our e-commerce domain graph (keeping `Customer`, `Order`, `Product`, `Gift card`):
1. Propose **2 new classes** and **1 subclass chain** (at least 2 levels deep).
2. List **3 relationships** connecting the new classes to existing ones (specify direction: `Subject —property→ Object`).
3. List **2 attributes** (details/dates) and note whether each comes from a **top-down** policy discussion or a **bottom-up** table inspection.
4. Identify which existing source system (or a new system) should be authoritative for each attribute.
