# Chapter 7 — OWL and Advanced Ontology Rules

**Skill Step:** `06-add-owl-axioms-and-guard-sameas` ([06-add-owl-axioms-and-guard-sameas.md](file:///home/mohan/.agents/skills/ontology-semantic-layer/steps/06-add-owl-axioms-and-guard-sameas.md))
**Video Evidence Cited in Skill:** `[t=26:12]` (`shot316.jpg`), `[t=26:31]` (`shot321.jpg`), `[t=26:46]` (`shot326.jpg`), `[t=26:56]` (`shot329.jpg`), `[t=27:18]`–`[t=27:41]` (`shot340.jpg`), `[t=27:50]`–`[t=28:00]` (`shot344.jpg`), `[t=30:47]`

## Learning Objectives

After completing this chapter, you will be able to:

1. Use OWL's four axioms (**disjoint classes**, **inverse properties**, **transitive properties**, **functional properties**) to close RDFS's four expressiveness gaps.
2. Read a complete OWL Turtle file line by line and trace expected inferences conceptually.
3. Explain the **No Unique Name Assumption** and how `owl:FunctionalProperty` can silently infer **`owl:sameAs`** merges.
4. Explain the **Open World Assumption** (*"missing isn't false; it just hasn't been said yet"*).
5. Use **`owl:differentFrom`** to guard against unintended identity merges.

---

## 7.1 OWL Fundamentals

**OWL** (Web Ontology Language) builds directly on top of RDF and RDFS—still written as triples!—to express richer logical rules called **axioms**.

> **Scope Note from the Source Skill (`SKILL.md` Known gaps, `[t=30:47]`):** The source talk *intentionally skips* OWL's underlying mathematical formal logic (**Description Logic**). This guide stays faithful to that scope and teaches OWL operationally through the exact four axioms and two semantic surprises demonstrated in Step 06.

---

## 7.2 Four OWL Axioms Filling RDFS's Gaps

Look at the four gaps listed at the end of Chapter 6 (`shot316.jpg`–`shot329.jpg`):

![Four OWL Axioms Filling RDFS Expressiveness Gaps](assets/diagrams/07-owl-four-axioms.svg)

| # | RDFS Gap | OWL Axiom | E-Commerce Example | What an OWL Reasoner Does |
|---|---|---|---|---|
| **1** | Disjoint classes | `owl:disjointWith` | `store:Jacket owl:disjointWith store:Shoes .` | Flags a logical **contradiction** if one item is typed as both a `Jacket` and `Shoes`. |
| **2** | Opposites | `owl:inverseOf` | `store:places owl:inverseOf store:placedBy .` | From `customer:maria store:places order:42 .`, infers `order:42 store:placedBy customer:maria .` Either direction can be stored! |
| **3** | Chains | `owl:TransitiveProperty` | `store:contains a owl:TransitiveProperty .` | From `order:42 → bundle:winter-1 → item:42-1`, infers `order:42 store:contains item:42-1 .` (alongside scarf & gloves in `shot326.jpg`). |
| **4** | At most one | `owl:FunctionalProperty` | `store:placedBy a owl:FunctionalProperty .` | Declares each order has **at most one** `placedBy` target — **WAIT: read Section 7.4 before celebrating!** |

---

## 7.3 Complete OWL Example (Line-by-Line Explanation)

**[Source Skill Material + Adaptation]** **[Specification Only — Not Executed]**
Full standalone file: [examples/04-store-owl.ttl](examples/04-store-owl.ttl).

```turtle
# Complete OWL Axioms Example (Chapter 7 / Skill Step 06)
@prefix owl:      <http://www.w3.org/2002/07/owl#> .
@prefix rdfs:     <http://www.w3.org/2000/01/rdf-schema#> .
@prefix store:    <https://store.example/ns#> .
@prefix order:    <https://store.example/order/> .
@prefix customer: <https://store.example/customer/> .
@prefix import:   <https://store.example/import/> .
@prefix bundle:   <https://store.example/bundle/> .
@prefix item:     <https://store.example/item/> .

# Standard OWL ontology header (adaptation for completeness)
<https://store.example/ontology> a owl:Ontology .

# 1. Disjoint classes
store:Jacket owl:disjointWith store:Shoes .

# 2. Inverse properties
store:places owl:inverseOf store:placedBy .

# 3. Transitive properties
store:contains a owl:TransitiveProperty .

# 4. Functional properties
store:placedBy a owl:FunctionalProperty .

# Sample facts illustrating inverse & transitive inference
customer:maria  store:places   order:42 .
order:42        store:contains bundle:winter-1 .
bundle:winter-1 store:contains item:42-1 .

# Sample facts illustrating the No Unique Name Assumption (owl:sameAs surprise)
order:42 store:placedBy customer:maria .
order:42 store:placedBy import:sam .

# Optional guard (uncomment ONLY when the two IRIs denote distinct people):
# customer:maria owl:differentFrom import:sam .
```

### Line-by-Line Breakdown

| Line(s) | Explanation |
|---|---|
| `@prefix owl: <http://www.w3.org/2002/07/owl#> .` | Standard W3C OWL namespace. |
| `<https://store.example/ontology> a owl:Ontology .` | Declares this file as an OWL ontology document (added adaptation for clean OWL tooling compatibility). |
| `store:Jacket owl:disjointWith store:Shoes .` | No individual can belong to both classes simultaneously. |
| `store:places owl:inverseOf store:placedBy .` | If `X places Y`, then `Y placedBy X` (and vice versa). Great when one legacy system stores `customer → order` and another stores `order → customer`. |
| `store:contains a owl:TransitiveProperty .` | If `A contains B` and `B contains C`, then `A contains C` across any chain length. |
| `store:placedBy a owl:FunctionalProperty .` | A given subject (`order:42`) may link via `store:placedBy` to at most one real-world entity. |
| `order:42 store:placedBy customer:maria .` + `import:sam` | Two different IRIs point from the same order! See Surprise #1 below. |
| `# customer:maria owl:differentFrom import:sam .` | Commented out on purpose so you can see what happens *without* it vs. *with* it. |

---

## 7.4 OWL's Two Famous Surprises

Most beginners—especially anyone used to SQL primary keys—get burned by OWL's two foundational assumptions (`shot340.jpg`, `shot344.jpg`).

### Surprise 1: No Unique Name Assumption → Silent `owl:sameAs` Merge (`[t=27:18]`–`[t=27:41]`)

In a relational database, two different IDs (`customer:maria` and `import:sam`) are assumed to be **two different people**.

**OWL makes NO Unique Name Assumption.** Two different IRIs *might* just be two nicknames for the exact same real-world person!

So when an OWL reasoner sees (using the prefixes declared in Section 7.3 / `examples/04-store-owl.ttl`):
```text
store:placedBy a owl:FunctionalProperty .   # at most one real customer per order
order:42 store:placedBy customer:maria .
order:42 store:placedBy import:sam .
```
It does **NOT** reject the bad import as an error! Instead, it says: *"Oh, an order can only have one customer, so Maria and Sam must actually be the same person!"*—and silently infers:

```text
customer:maria owl:sameAs import:sam .
```

**Real-world danger:** Merging `customer:maria` and `import:sam` can leak Maria's private order history directly to Sam (`steps/06-add-owl-axioms-and-guard-sameas.md`).

**The Guard — `owl:differentFrom` (`[t=27:50]`, `shot344.jpg`):**
If you explicitly store:
```text
customer:maria owl:differentFrom import:sam .
```
then asserting that both placed `order:42` becomes a **logical contradiction** instead of a silent identity merge! *(Notice the label in `shot344.jpg`: `IF STORED (IT ISN'T)`—without explicitly declaring distinctness across thousands of customers, OWL stays silent.)*

### Surprise 2: Open World Assumption (`[t=27:50]`, `shot344.jpg`)

> **Open World Assumption:** *Missing isn't false. It just hasn't been said yet.*

In SQL or standard app code, if `order:43` has **no customer listed**, you consider that a missing/invalid record. In OWL, the reasoner assumes the customer simply **exists somewhere out in the world and hasn't been recorded yet**—so `order:43` produces **zero OWL errors**!

---

## 7.5 Common Mistakes and Limitations

- **Blindly trusting inferred `owl:sameAs` links:** Never auto-merge messy imported records just because a functional property inferred `owl:sameAs` (`[t=27:41]`).
- **Using OWL to catch missing required fields:** Because of the Open World Assumption, OWL will *not* complain that `order:43` lacks a customer.
- **Confusing `owl:disjointWith` and `owl:differentFrom`:** Use `owl:disjointWith` between **classes** (`Jacket` vs. `Shoes`), and `owl:differentFrom` between **instances** (`customer:maria` vs. `import:sam`).

### Connection to Previous Chapters

**Chapter 6 (Step 05)** gave us `rdfs:subClassOf`, `rdfs:domain`, and `rdfs:range`, and flagged four gaps. **Chapter 7 (Step 06)** filled all four with OWL axioms (`disjointWith`, `inverseOf`, `TransitiveProperty`, `FunctionalProperty`), while uncovering a crucial limitation: OWL works under an **open world** and **no unique names**. Next, **Chapter 8 (Step 07)** solves data validation properly with **SHACL**.

---

## Exercises — Chapter 7 **[Newly Created Adaptation]**

**Exercise 7.1 — Choose the Right OWL Axiom (and Spot the Merge)**
1. A supplier system records `warehouse:W1 store:ships box:B1` while our shipping system records `box:B1 store:shippedFrom warehouse:W1`. Which OWL axiom connects them automatically? Write the Turtle triple.
2. Suppose `box:B1 store:packedInside pallet:P9` and `pallet:P9 store:packedInside truck:T3`. Which OWL axiom lets a reasoner infer `box:B1 store:packedInside truck:T3`? Write the Turtle axiom.
3. Suppose `store:GiftCard owl:disjointWith store:Clothing .` is declared, and a bad import tags `item:55` as **both** `store:GiftCard` and `store:Clothing`. What happens in an OWL reasoner?
4. Suppose `store:hasTrackingNumber a owl:FunctionalProperty .` and `order:88` gets linked to both `tracking:AAA` and `tracking:BBB` from two imports. What surprising triple does OWL infer—and how do you guard against it?
