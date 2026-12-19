# Chapter 4 — Reusing Shared Vocabularies

**Skill Step:** `03-reuse-shared-vocabularies` ([03-reuse-shared-vocabularies.md](file:///home/mohan/.agents/skills/ontology-semantic-layer/steps/03-reuse-shared-vocabularies.md))
**Video Evidence Cited in Skill:** `[t=17:30]`–`[t=19:13]`, `[t=19:32]`–`[t=19:33]` (`shot236.jpg`)

## Learning Objectives

After completing this chapter, you will be able to:

1. Explain what a **shared vocabulary** is and why reusing one beats inventing custom duplicates.
2. Recognize the four standard vocabularies cited in the skill: **schema.org**, **FIBO**, **SNOMED**, and **GS1**.
3. Decide which terms to borrow from a standard and when **custom local concepts or rules** are still necessary.
4. Explain why importing `schema.org` alone does **not** automatically make local business policies derivable (`shot236.jpg`).

---

## 4.1 What Are Shared Vocabularies?

A **shared vocabulary** (or industry ontology) is a publicly maintained, agreed-upon set of class and property names that thousands of organizations already use to describe the same concepts.

Instead of inventing your own private word `myCompany:daysAllowedToSendBackItem`, you borrow a standard term like `schema:merchantReturnDays` (`shot236.jpg`), whose published meaning is already:

> *"...the number of days (counts from: **the delivery date**) that a product can be returned."*

### Why Reuse Existing Vocabularies?

1. **Interoperability:** External partners, suppliers, search engines, and partner agents already understand standard terms without translating custom dictionaries.
2. **Less bikeshedding:** Committees of domain experts already spent years refining edge cases (like what a return window counts from, or how loans differ from mortgages).
3. **Clearer definitions:** Published definitions reduce ambiguity—aligning directly with Chapter 2's goal of eliminating guesswork.

---

## 4.2 Four Shared Vocabularies Cited in the Skill

**[Source Skill Material]** (`steps/03-reuse-shared-vocabularies.md`, `[t=17:30]`–`[t=19:13]`)

| Vocabulary | Domain | What It Provides (as cited in Skill) |
|---|---|---|
| **`schema.org`** | General web / e-commerce | Products (`schema:Product`), orders, people, return policies — e.g., `schema:merchantReturnDays` (*days from delivery date a product can be returned*). |
| **FIBO** | Finance | *Financial Industry Business Ontology* — separates loan types, mortgages, and claims. |
| **SNOMED** | Healthcare | Clinical concept codes and hierarchies (e.g., `viral pneumonia → pneumonia → lung disease`). |
| **GS1** | Retail / supply chain | Global product identifiers behind barcodes. |

*(Note: This guide preserves the skill's concise treatment and does not invent syntax examples for FIBO, SNOMED, or GS1 beyond what the skill summarizes.)*

---

## 4.3 When to Reuse vs. When Custom Concepts Are Necessary

You almost never copy an entire external vocabulary wholesale, and you rarely invent *everything* from scratch. Borrow **only the terms you need** (`{domain-vocabulary}` parameter), map your internal concepts to them, and add custom terms/rules for what is unique to your business:

![Shared Vocabulary Reuse and Local Rule Layering](assets/diagrams/04-shared-vocab-layering.svg)

### The Crucial Lesson from `shot236.jpg`

Look at the bottom box in the diagram above (directly from `steps/03-reuse-shared-vocabularies.md`, `[t=19:32]`):

- `schema.org` gives you `schema:merchantReturnDays` (and `schema:Product`).
- **However, `schema.org` alone does NOT state:** `Jacket ⊂ Clothing` (that a jacket is a kind of clothing).
- Therefore, **`"the 30-day policy applies [to this jacket]"` is NOT derivable from `schema.org` alone!**

Shared vocabularies give you **shared names and meanings**, *not* your company's complete local hierarchy or policy rulebook. You still have to encode those local rules yourself in RDFS and OWL (Chapters 6 and 7).

---

## 4.4 Practical E-Commerce Mapping Decision Table **[Source Skill Material + Adaptation]**

| Domain Concept (from Ch. 3) | Reuse or Custom? | Target Term / Note |
|---|---|---|
| Generic product | Reuse (`schema.org`) | `schema:Product` *(cited in Step 04 `shot256.jpg`)* |
| Return window days | Reuse (`schema.org`) | `schema:merchantReturnDays` *(cited in Step 03 `shot236.jpg`)* |
| `Jacket`, `Outerwear`, `Clothing` hierarchy | Custom local taxonomy | `store:Jacket`, `store:Outerwear`, `store:Clothing` *(plus `rdfs:subClassOf` rules in Ch. 6)* |
| `placedBy` / `places` / `deliveredOn` | Custom local terms | `store:placedBy`, `store:places`, `store:deliveredOn` *(as modeled in Steps 04–07)* |
| Company rule: "Clothing = 30 days" | Custom local rule | Policy attached locally to `store:Clothing` |

---

## 4.5 Common Mistakes and Limitations

- **Treating a vocabulary as a complete rule set:** Borrowing `schema.org` terms does not magically infer subclass hierarchies or validate bad data (`[t=19:32]`).
- **Inventing duplicates without checking:** Creating `store:returnPolicyWindowLengthInDays` when `schema:merchantReturnDays` already matches your exact meaning creates unnecessary mapping overhead later.
- **Forcing an imperfect match:** Do not reuse a standard term whose definition *almost* matches—if `external:delivered` means *warehouse dispatch* and yours means *doorstep delivery*, mapping them together reintroduces the exact ambiguity Chapter 2 tried to eliminate.
- **Ignoring mapping effort:** Even when reusing standards, mapping internal tables and naming conventions to shared terms still takes deliberate engineering effort.

### Connection to Previous Chapters

In **Chapter 3 (Step 02)**, we drafted our domain graph using friendly labels like `Product`, `Order`, and `return days`. In **Chapter 4 (Step 03)**, we mapped reusable concepts to standards (`schema:Product`, `schema:merchantReturnDays`) and flagged gaps needing local rules (`Jacket ⊂ Clothing`). Next, **Chapter 5 (Step 04)** shifts from conceptual modeling into formal W3C machine-readable syntax: **RDF triples, IRIs, typed literals, Turtle, and SPARQL**.

---

## Exercises — Chapter 4 **[Newly Created Adaptation]**

**Exercise 4.1 — Reuse or Define Locally?**
For each concept below, pick **(1)** which vocabulary from this chapter fits best (`schema.org`, `FIBO`, `SNOMED`, `GS1`, or **Custom local term**), and **(2)** state whether a local business rule is still required on top:
1. A globally unique barcode identifier on a box of winter boots.
2. The fact that *"clearance final-sale jackets cannot be returned after 7 days."*
3. A standardized medical code stating viral pneumonia is a type of pneumonia.
4. A mortgage product distinction in a banking knowledge graph.
5. The number of days from delivery that a standard product can be returned.
