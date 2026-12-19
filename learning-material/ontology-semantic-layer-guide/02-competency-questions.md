# Chapter 2 — Competency Questions

**Skill Step:** `01-define-competency-questions` ([01-define-competency-questions.md](file:///home/mohan/.agents/skills/ontology-semantic-layer/steps/01-define-competency-questions.md))
**Video Evidence Cited in Skill:** `[t=02:32]`, `[t=02:37]`, `[t=16:11]`, `[t=16:25]`, `[t=35:50]`, `[t=36:21]`

> **Evidence Note:** As inspected in the skill files, Step 01 cites `shot178.jpg` and `shot197.jpg` for its quote references even though those two images visually depict Step 02 slides (*"dots + lines = a graph"* and *"TOP-DOWN"*). The concepts and quotes themselves come from the video transcript in `provenance.json`.

## Learning Objectives

After completing this chapter, you will be able to:

1. Explain what a **competency question** is and why ontology modeling starts there.
2. Audit domain questions and policies to uncover **ambiguous business terms**.
3. Define the **scope** of an ontology using documented questions and authoritative definitions.
4. Apply the skill's Step 01 decision check before moving into graph modeling.

---

## 2.1 What Are Competency Questions?

**[Source Skill Material]** Step 01 begins with a blunt rule:

> *"If the ontology cannot answer real questions, it is just a drawing."* (`steps/01-define-competency-questions.md`, `[t=16:11]`)

A **competency question** is a concrete, plain-language question that your finished system, ontology, or AI agent **must be able to answer** correctly.

In the e-commerce order and returns example from the skill, the primary competency question is simple and concrete:

- **`"Can I still return this?"`** (`{domain-question}` parameter in Step 01)

From that single question, a team can immediately discover which concepts must be modeled (customer, order, item/product, clothing category, return policy, delivery date) and which concepts are **out of scope** (for instance, warehouse shelf temperature or ad-campaign clicks do not help answer *"Can I still return this?"*).

### Why Do Competency Questions Exist?

Without competency questions, teams tend to model *everything* in the company—creating massive, fragile diagrams that take months to build and still fail to answer real customer support questions. Starting with real questions keeps your ontology small, testable, and focused on business value.

---

## 2.2 Identifying Ambiguous Business Terms

Once you have written down your target questions, Step 01 tells you to **audit every key term** in those questions—and in the policies behind them—for ambiguity across teams and systems.

![Disambiguating Business Terms from Competency Questions](assets/diagrams/02-competency-ambiguity.svg)

Look at the exact examples cited in `steps/01-define-competency-questions.md`:

| Term in Question or Policy | Ambiguous Meanings Across Systems | Authoritative Choice Needed |
|---|---|---|
| **`delivered`** | **Warehouse system:** left the building. **Courier system:** arrived at the customer's doorstep. | Pick one authoritative sense (in Chapter 9, the courier's `shipping.delivered_at` is chosen). |
| **`30 days`** *(return window)* | Could count from **ordered date**, **shipped date**, or **delivered date**. | Explicitly write: *counts from delivery date*. |
| **`revenue`** *(cross-department example)* | Means different things to different departments (e.g., gross bookings vs. net collected cash). | Must be disambiguated explicitly per business definition before modeling. |

> **Skill Caveat (`[t=02:37]`, `[t=36:21]`):** Never rely on an LLM to guess which sense of a business term applies. Meaning must be agreed on by humans and written down explicitly.

---

## 2.3 Defining the Scope of an Ontology

Think of Step 01 as writing a short **Ontology Charter** before touching any diagram or Turtle syntax. Using the skill's parameters (`{domain-question}`, `{ambiguous-term}`), your charter answers three things:

1. **Target competency questions:** What exact questions must the system answer?
2. **Disambiguated term glossary:** Which definition and which source system is authoritative for every ambiguous word or date?
3. **Architecture gate:** Is a shared ontology / semantic layer actually warranted here (`[t=35:50]`)?
   - Small, single-agent, narrow scope → consider renaming a column, database view, tool, or markdown instructions.
   - Multi-agent, multi-team, shared ambiguous terms → proceed to Step 02 (Chapter 3).

---

## 2.4 Practical E-Commerce Example **[Source Skill Material + Adaptation]**

Below is a completed Step 01 worksheet for our running e-commerce returns system. The primary question and term conflicts come directly from the skill; the extra supporting questions are **[Newly Created Adaptations]** showing how teams expand a scope cleanly:

- **Core question** *[Source Skill]*: `"Can I still return this?"` (or `"Can I just return the jacket?"` in Chapter 9)
- **Additional in-scope questions** *[Adaptation]*:
  - *"Which items belong to order #42, including items inside a bundle?"*
  - *"Which return window applies to a winter jacket?"*
  - *"Is order #42 linked to one valid customer, or is the record corrupted?"*
- **Out of scope** *[Adaptation]*:
  - Supplier manufacturing schedules, website clickstream analytics, employee payroll.
- **Ambiguity audit** *[Source Skill]*:
  - `delivered` → **Authoritative definition:** courier doorstep delivery timestamp (`Shipping system`), **not** warehouse dispatch.
  - `30 days` → **Authoritative definition:** 30 calendar days counting from the courier delivery date.
- **Semantic layer justified?** Yes—Orders, Shipping, Support Chat, Dashboards, and AI Agents all share these terms.

---

## 2.5 Common Mistakes and Limitations

- **Starting with tools instead of questions:** Jumping straight into writing Turtle files or installing a graph database before agreeing on what `"delivered"` means just automates confusion faster.
- **Writing vague questions:** *"Tell me about orders"* gives you no boundary. Prefer concrete questions that can be judged right or wrong (*"Can Maria return item 42-1 today?"*).
- **Leaving date anchors unspoken:** Saying *"30-day return policy"* without specifying *"counts from delivery date"* invites silent bugs in Chapter 9's SQL query.

### Connection to Previous Chapters

Chapter 1 introduced the Gruber + Borst formula (*shared, explicit, formal*). **Chapter 2 (Step 01)** produces the first half of that promise—**shared, explicit** questions and definitions. Next, **Chapter 3 (Step 02)** turns those agreed terms into your first visual **domain graph**.

---

## Exercises — Chapter 2 **[Newly Created Adaptation]**

**Exercise 2.1 — Write Competency Questions & Audit Ambiguity**
Imagine an e-commerce returns team also handles **partial refunds for damaged items** and **gift card purchases**.
1. Write **3 concrete competency questions** the returns agent must answer.
2. Identify **at least 2 potentially ambiguous terms** in those questions (for example, words involving dates, status, or money) and write **two conflicting interpretations** each term could have across different teams.
3. For each term, write a one-sentence **authoritative definition** naming which system owns it.
