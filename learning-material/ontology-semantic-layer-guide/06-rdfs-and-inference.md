# Chapter 6 — RDFS and Inference

**Skill Step:** `05-add-rdfs-classes-and-inference` ([05-add-rdfs-classes-and-inference.md](file:///home/mohan/.agents/skills/ontology-semantic-layer/steps/05-add-rdfs-classes-and-inference.md))
**Video Evidence Cited in Skill:** `[t=23:02]` (`shot276.jpg`), `[t=23:38]` (`shot283.jpg`), `[t=23:50]` (`shot286.jpg`), `[t=23:54]`–`[t=24:10]` (`shot293.jpg`), `[t=24:35]`

## Learning Objectives

After completing this chapter, you will be able to:

1. Define class hierarchies using **`rdfs:subClassOf`** so policies attached to parent classes apply to narrower classes.
2. Declare **`rdfs:domain`** and **`rdfs:range`** to describe what classes sit on each side of a relationship.
3. Trace step by step how an **RDFS reasoner** derives new implicit triples from facts + rules.
4. Explain clearly why **RDFS inference is NOT data validation** (using the `giftcard:GC-7781` trap).
5. Name the four expressiveness gaps that RDFS cannot handle (leading into OWL in Chapter 7).

---

## 6.1 Stepping One Level Up: Rules Written as Triples

In Chapter 5, every triple described an **instance fact** (*Maria placed order 42*). **RDFS** (RDF Schema) uses the **exact same triple format**—subject, predicate, object—to write **schema rules one level up**, describing *kinds of things* and *relationships*.

Step 05 focuses on two core RDFS capabilities (`shot276.jpg`):
1. **Classes & subclasses** (`rdfs:subClassOf`)
2. **Domain & range** (`rdfs:domain` and `rdfs:range`)

![RDFS Inference Flow and the Gift Card Trap](assets/diagrams/06-rdfs-inference-flow.svg)

---

## 6.2 Class Hierarchies with `rdfs:subClassOf`

Suppose your store's 30-day return rule is attached to `store:Clothing`, while your catalog labels item `42-1` specifically as a `store:Jacket`. Without hierarchy rules, a computer has no idea a jacket is clothing!

By writing two `rdfs:subClassOf` triples, you link narrower kinds to broader kinds:

- `store:Jacket rdfs:subClassOf store:Outerwear .` *(every Jacket is an Outerwear)*
- `store:Outerwear rdfs:subClassOf store:Clothing .` *(every Outerwear is Clothing)*

When you feed the **fact** (`item:42-1 a store:Jacket .`) and those **rules** into an RDFS reasoner (`shot283.jpg`):

1. From `item:42-1 a store:Jacket` + `Jacket subClassOf Outerwear` → infers `item:42-1 a store:Outerwear .`
2. From `item:42-1 a store:Outerwear` + `Outerwear subClassOf Clothing` → **infers `item:42-1 a store:Clothing .`**

Now **every policy attached to `store:Clothing`** (such as the 30-day return window) automatically applies to jackets—and to coats, sweaters, and every future subclass you add under `Clothing`.

---

## 6.3 Relationship Sides with `rdfs:domain` and `rdfs:range`

Every relationship arrow has a **starting side** and an **ending side** (`shot276.jpg`, `shot286.jpg`):

- **`rdfs:domain`** declares the class of the **subject** (left side of the arrow).
- **`rdfs:range`** declares the class of the **object** (right side of the arrow).

```text
  [ store:Order ]  ──── store:placedBy ────►  [ store:Customer ]
   (rdfs:domain)                                 (rdfs:range)
```

Given the fact `order:42 store:placedBy customer:maria .` and the two rules:
- `store:placedBy rdfs:domain store:Order .`
- `store:placedBy rdfs:range store:Customer .`

An RDFS reasoner infers **both**:
- `order:42 a store:Order .` *(by domain)*
- `customer:maria a store:Customer .` *(by range — shown in `shot286.jpg`)*

Notice you never had to manually tag `customer:maria a store:Customer` for the reasoner to deduce it!

---

## 6.4 Complete RDFS Example (Line-by-Line Explanation)

**[Source Skill Material + Adaptation]** **[Specification Only — Not Executed]**
Full standalone file: [examples/03-store-rdfs.ttl](examples/03-store-rdfs.ttl).

```turtle
# Complete RDFS Schema + Facts Example (Chapter 6 / Skill Step 05)
@prefix rdfs:     <http://www.w3.org/2000/01/rdf-schema#> .
@prefix store:    <https://store.example/ns#> .
@prefix order:    <https://store.example/order/> .
@prefix customer: <https://store.example/customer/> .
@prefix item:     <https://store.example/item/> .
@prefix giftcard: <https://store.example/giftcard/> .

# --- Subclass hierarchy (rules) ---
store:Jacket    rdfs:subClassOf store:Outerwear .
store:Outerwear rdfs:subClassOf store:Clothing .
store:Clothing  rdfs:subClassOf store:Product .

# --- Domain & range (rules) ---
store:placedBy rdfs:domain store:Order .
store:placedBy rdfs:range  store:Customer .

# --- Instance facts ---
item:42-1 a store:Jacket .
order:42  store:placedBy customer:maria .

# --- Demonstration of why RDFS is NOT validation ---
order:45 store:placedBy giftcard:GC-7781 .
```

### Line-by-Line Breakdown

| Line(s) | Meaning |
|---|---|
| `@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .` | Standard W3C RDFS namespace needed for `rdfs:subClassOf`, `rdfs:domain`, and `rdfs:range`. |
| `@prefix store:` .. `@prefix giftcard:` | Local namespaces for schema classes/properties and instance IRIs. |
| `store:Jacket rdfs:subClassOf store:Outerwear .` | Declares `Jacket` as a subclass of `Outerwear`. |
| `store:Outerwear rdfs:subClassOf store:Clothing .` | Declares `Outerwear` as a subclass of `Clothing`. |
| `store:Clothing rdfs:subClassOf store:Product .` | Completes the taxonomy chain from Ch. 3 (`shot205.jpg`). *(Adaptation joining Ch. 3 + Ch. 6.)* |
| `store:placedBy rdfs:domain store:Order .` | Anything appearing as the **subject** of `store:placedBy` is inferred to be a `store:Order`. |
| `store:placedBy rdfs:range store:Customer .` | Anything appearing as the **object** of `store:placedBy` is inferred to be a `store:Customer`. |
| `item:42-1 a store:Jacket .` | Instance fact enabling inference up to `Outerwear`, `Clothing`, and `Product`. |
| `order:42 store:placedBy customer:maria .` | Instance fact enabling `order:42 a store:Order` and `customer:maria a store:Customer`. |
| `order:45 store:placedBy giftcard:GC-7781 .` | Bad data! Used below to show why RDFS silently produces a nonsense conclusion instead of rejecting it. |

---

## 6.5 Critical Rule: RDFS Concludes — It Does NOT Check!

If you come from SQL databases or JSON Schema, your instinct is to read `rdfs:range store:Customer` as *"reject anything that isn't a Customer."* **That instinct is wrong in RDFS!** (`shot293.jpg`, `[t=23:54]`–`[t=24:09]`)

Look at what happens when dirty data sneaks into the graph:

```text
Fact:   order:45 store:placedBy giftcard:GC-7781 .
Rule:   store:placedBy rdfs:range store:Customer .
Result: RDFS raises NO ERROR!
        Instead, it infers: giftcard:GC-7781 a store:Customer .
```

Suddenly a **gift card appears on your Customer list** alongside Maria and Sam (`shot293.jpg`). RDFS blindly **trusts** every fact it receives and uses `domain`/`range` as **inference rules**, never as gatekeepers.

*(Wait until Chapter 8 — **SHACL** is the tool that actually rejects `giftcard:GC-7781`!)*

---

## 6.6 Four Things RDFS Cannot Express

Step 05 explicitly notes four real-world rules that RDFS lacks (`[t=24:35]`):

1. **Disjoint classes** — saying two classes can never overlap (e.g., a `Jacket` is never `Shoes`).
2. **Inverse properties** — saying `places` and `placedBy` are opposite directions of the same link.
3. **Transitive chains** — walking `order → bundle → item` to infer `order contains item`.
4. **Functional (at-most-one) cardinality** — saying an order can be placed by at most one customer.

---

## 6.7 Common Mistakes and Limitations

- **Treating `rdfs:domain` / `rdfs:range` as input validation:** They generate new types rather than throwing errors on bad records (`[t=24:09]`).
- **Forgetting to attach subclasses cleanly:** If `store:Jacket` is not linked up to `store:Clothing`, the return rule stays unreachable (the exact gap flagged in Chapter 4).
- **Assuming RDFS replaces OWL or SHACL:** RDFS handles only lightweight hierarchies and domain/range inference.

### Connection to Previous Chapters

**Chapter 4 (Step 03)** showed that `schema.org` alone lacked `Jacket ⊂ Clothing`, and **Chapter 5 (Step 04)** gave us RDF triples to encode facts. **Chapter 6 (Step 05)** fills in that subclass chain with `rdfs:subClassOf` and adds `rdfs:domain`/`rdfs:range`. Next, **Chapter 7 (Step 06)** introduces **OWL** to plug RDFS's four expressiveness gaps—along with two important logical surprises.

---

## Exercises — Chapter 6 **[Newly Created Adaptation]**

**Exercise 6.1 — Trace RDFS Inference**
Suppose our store adds these rules and facts:
```turtle
@prefix rdfs:     <http://www.w3.org/2000/01/rdf-schema#> .
@prefix store:    <https://store.example/ns#> .
@prefix item:     <https://store.example/item/> .
@prefix shipment: <https://store.example/shipment/> .
@prefix coupon:   <https://store.example/coupon/> .

store:RunningShoes rdfs:subClassOf store:Shoes .
store:Shoes        rdfs:subClassOf store:Footwear .
store:Footwear     rdfs:subClassOf store:Product .
store:hasCarrier   rdfs:domain     store:Shipment .
store:hasCarrier   rdfs:range      store:Carrier .

item:77-2 a store:RunningShoes .
shipment:S1 store:hasCarrier coupon:SAVE10 .
```
1. List **all implicit types** an RDFS reasoner will infer for `item:77-2`.
2. List **both implicit types** inferred from `shipment:S1 store:hasCarrier coupon:SAVE10 .`.
3. Explain in one sentence why the second conclusion shows a **problem** if you treat RDFS as validation.
