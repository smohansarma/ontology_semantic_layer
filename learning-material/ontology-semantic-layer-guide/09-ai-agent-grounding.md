# Chapter 9 — AI Agent Grounding with a Semantic Layer

**Skill Step:** `08-ground-agent-with-semantic-layer` ([08-ground-agent-with-semantic-layer.md](file:///home/mohan/.agents/skills/ontology-semantic-layer/steps/08-ground-agent-with-semantic-layer.md))
**Video Evidence Cited in Skill:** `[t=32:10]`–`[t=34:36]` (`shot420.jpg`), `[t=34:27]`, `[t=35:34]`–`[t=35:35]` (`shot441.jpg`), `[t=37:26]`

## Learning Objectives

After completing this chapter, you will be able to:

1. Explain why LLM agents need **semantic grounding** (*"probabilistic reasoning on the inside, logical guardrails on the outside"*).
2. Walk through all **five steps** of the skill's neurosymbolic grounding loop using the jacket return scenario (`shot420.jpg`).
3. Contrast **ontology tool calls** against raw SQL generation or guessing from memory.
4. Trace how ontology concepts map deterministically to physical SQL columns (`delivered → shipping.delivered_at`).
5. Explain what an **auditable provenance receipt** is and why it beats free-form chain-of-thought rationalization.
6. Recognize which LLM failure modes remain even *with* semantic grounding.

---

## 9.1 Why LLM Agents Need Semantic Grounding

Left alone, an LLM answering *"Can I just return the jacket? It fits like a sleeping bag"* might:
- Hallucinate an outdated return window (e.g., 14 days instead of 30).
- Query the **warehouse dispatch date** instead of the **courier doorstep date**.
- Invent SQL joins against stale or wrongly named tables.
- Produce a persuasive but unverifiable explanation (*chain-of-thought rationalization*).

The semantic layer solves this through **neurosymbolic AI** (`SKILL.md`, Step 08): **keep the LLM for what it is great at** (interpreting messy human language), and **hand rules, inference, data lookup, and math to deterministic symbolic systems**.

---

## 9.2 The Five-Step Neurosymbolic Grounding Loop

![Five-Step Neurosymbolic Agent Grounding Loop](assets/diagrams/09-agent-grounding-loop.svg)

Look at how Maria's real support chat flows through all five steps (`shot420.jpg`, `[t=32:10]`–`[t=34:36]`):

### Step 1 — Question *(The Guessing Part)*
Maria writes in support chat: **`"Can I just return the jacket?"`** (*"fits like a sleeping bag"*).
The **language model** interprets messy natural language and identifies intent and candidate entities (`item:42-1`, `order:42`).

### Step 2 — Tool Call *(Speaks the Ontology's Language)*
Instead of answering from memory or writing raw SQL against physical table names, the LLM calls a typed tool built on ontology identifiers:
```text
returnWindow(item: item:42-1, order: order:42)
# typed: Jacket
```

### Step 3 — Ontology Reasoner *(Chapters 6 & 7 in Action)*
The reasoner connects the dots automatically:
- **Transitive `contains` (Ch. 7):** `order 42 → winter bundle → item 42-1` proves `item:42-1` belongs to `order:42`.
- **`rdfs:subClassOf` (Ch. 6):** `item:42-1` is a `Jacket` → `Outerwear` → **`Clothing`**.
- **Rule lookup (Ch. 3–4):** `Clothing` carries the rule **`Return within 30 days / counts from: delivery date`**.

### Step 4 — Mappings → Deterministic SQL Query *(Chapter 3 in Action)*
The semantic layer maps the ontology term `"delivered"` to the **authoritative physical column**—choosing the **courier system** (`shipping.delivered_at`), *not* the warehouse dispatch timestamp. Then it deterministically builds and executes the SQL query ([examples/07-delivery-date.sql](examples/07-delivery-date.sql)):

**[Source Skill Material]** **[Specification Only — Not Executed]**
```sql
SELECT s.delivered_at
FROM orders o
JOIN shipping s ON s.order_id = o.order_id
WHERE o.order_id = 42;
-- -> delivered_at = 2026-10-23
```

#### Line-by-Line SQL Explanation

| Line | Meaning |
|---|---|
| `SELECT s.delivered_at` | Retrieves the authoritative courier delivery date column mapped from `"delivered"`. |
| `FROM orders o` | Reads from the `Orders system` table (`order_id: 42`, `customer: customer:maria` in `shot420.jpg`). |
| `JOIN shipping s ON s.order_id = o.order_id` | Connects each order to its matching shipping record (`order_id: 42`, `delivered_at: 2026-10-23`). |
| `WHERE o.order_id = 42;` | Filters strictly to Maria's order (`order:42`). |

### Step 5 — Answer with Auditable Receipt
The system compares `2026-10-23` against today's date (in the talk's example, **25 days ago**, leaving `30 - 25 = 5 days left`) and replies **`"Yes · 5 days left to return it"`** alongside a structured **provenance receipt**:

```text
RECEIPT
rule    Clothing · 30 days
dates   delivered 25 days ago
tables  orders, shipping
answer  5 days left
```

> **Why Receipts Matter:** A receipt is a verifiable audit trail citing the exact rule, date calculation, and source tables—**not** a persuasive paragraph of LLM self-explanation.

---

## 9.3 How All Components Work Together

Publish the ontology + mappings **once** as the shared semantic layer (`shot441.jpg`, `[t=35:34]`):
- **Dashboards**, **customer apps**, and **AI agents** all read from that single substrate.
- When policy changes (e.g., *Clothing returns move from 30 days to 45 days*), you update the ontology **once**—every connected agent reflects the change automatically (*"thin agents on a smarter, shared substrate"*, `[t=37:26]`).
- **SHACL (Ch. 8)** continuously guards incoming stored records so garbage like `order:44`'s `"last Tuesday"` or `order:45`'s gift card never corrupts downstream queries.

---

## 9.4 Common Mistakes and Limitations

- **Assuming grounding eliminates *all* LLM errors (`[t=34:27]`):** Even with a perfect ontology, the LLM can still make mistakes in Step 1/2—for example, picking the **wrong `order_id`** from a customer with two recent orders! Keep **validation and guardrails around tool arguments** (and verify user ownership).
- **Letting the LLM bypass mappings with raw SQL:** Allowing free-form text-to-SQL reintroduces the `"delivered"` ambiguity across `orders` and `shipping` tables.
- **Treating Step 08 as a shipped runnable framework:** The installed skill documents the *architecture and contract* (`returnWindow`, SQL snippet, receipt format), **not** an executable agent harness, R2RML mapping engine, or database DDL.

### Connection to Previous Chapters

**Every single chapter** converges here:
- **Ch. 2 (Step 01)** decided the question (*"Can I return this?"*) and resolved `delivered`.
- **Ch. 3 (Step 02)** linked terms to `Orders system` and `Shipping system`.
- **Ch. 4 (Step 03)** aligned shared terms like `schema:merchantReturnDays`.
- **Ch. 5 (Step 04)** gave `order:42` and `item:42-1` unambiguous IRIs.
- **Ch. 6 (Step 05)** inferred `item:42-1` is `Clothing`.
- **Ch. 7 (Step 06)** inferred `order:42` contains `item:42-1` through the bundle.
- **Ch. 8 (Step 07)** verified stored orders are clean under closed-world SHACL shapes.
- **Ch. 9 (Step 08)** runs all of them together in one auditable 5-step loop!

---

## Exercises — Chapter 9 **[Newly Created Adaptation]**

**Exercise 9.1 — Trace the 5-Step Loop for a New Question**
Suppose `customer:maria` also ordered a pair of **shoes** (`item:42-2`, inside `order:42`, delivered on `2026-10-23`, **25 days ago**), and your store's policy states:
- `store:Footwear` has a **14-day return window** (counts from delivery date).
- `store:Shoes rdfs:subClassOf store:Footwear .`

Write out all **5 steps** of the grounding loop for Maria's question: *"Can I still return the shoes too?"*, including:
1. Question
2. Tool call
3. Reasoner deductions
4. Deterministic SQL query (reusing `orders` / `shipping`)
5. Final answer + `RECEIPT` (rule, dates, tables, answer)

*(Also note one LLM tool-argument mistake you should guard against in Step 2!)*
