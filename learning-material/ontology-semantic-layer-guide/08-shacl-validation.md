# Chapter 8 — SHACL Validation

**Skill Step:** `07-validate-data-with-shacl` ([07-validate-data-with-shacl.md](file:///home/mohan/.agents/skills/ontology-semantic-layer/steps/07-validate-data-with-shacl.md))
**Video Evidence Cited in Skill:** `[t=28:42]` (`shot355.jpg`), `[t=29:22]` (`shot367.jpg`), `[t=29:26]`–`[t=29:45]` (`shot371.jpg`), `[t=30:05]`

## Learning Objectives

After completing this chapter, you will be able to:

1. Explain what **SHACL** is and why it complements OWL rather than replacing it.
2. Read and author **`sh:NodeShape`** and **`sh:PropertyShape`** definitions in Turtle.
3. Apply core SHACL constraints: **`sh:minCount`**, **`sh:maxCount`**, **`sh:datatype`**, and **`sh:class`**.
4. Read a structured **SHACL validation report** (`sh:focusNode`, `sh:resultPath`, `sh:value`, `sh:sourceShape`).
5. Contrast **Open World (OWL)** vs. **Closed World (SHACL)** on concrete order records.

---

## 8.1 What Is SHACL?

**SHACL** (Shapes Constraint Language) is the W3C standard for **validating RDF data against explicit rules called shapes**—and yes, shapes themselves are also written as RDF triples (`shot355.jpg`).

If you have used JSON Schema, Pydantic, or SQL `NOT NULL` / `CHECK` / `FOREIGN KEY` constraints, SHACL fills that exact role for RDF knowledge graphs: it checks the **data you actually have stored right now** and tells you precisely what is broken.

---

## 8.2 NodeShape, PropertyShape, and Core Constraints

**[Source Skill Material]** **[Specification Only — Not Executed]**
Full standalone shapes file matching `shot355.jpg` verbatim: [examples/05-store-shacl.ttl](examples/05-store-shacl.ttl).

```turtle
# Complete SHACL Shapes Graph (Chapter 8 / Skill Step 07)
@prefix sh:    <http://www.w3.org/ns/shacl#> .
@prefix xsd:   <http://www.w3.org/2001/XMLSchema#> .
@prefix store: <https://store.example/ns#> .

store:OrderShape a sh:NodeShape ;
  sh:targetClass store:Order ;
  sh:property store:OrderCustomerShape ,
    [ sh:path store:deliveredOn ;
      sh:maxCount 1 ;
      sh:datatype xsd:date ] .

store:OrderCustomerShape a sh:PropertyShape ;
  sh:path store:placedBy ;
  sh:minCount 1 ;
  sh:maxCount 1 ;
  sh:class store:Customer .
```

### Line-by-Line Breakdown

| Line(s) | Concept | Plain-English Meaning |
|---|---|---|
| `@prefix sh: <http://www.w3.org/ns/shacl#> .` | SHACL namespace | Standard prefix for all SHACL terms. |
| `store:OrderShape a sh:NodeShape ;` | **`sh:NodeShape`** | Defines a bundle of rules about a *node* (here, orders). The semicolon `;` means *"same subject continues on the next line."* |
| `sh:targetClass store:Order ;` | Target selection | Apply this shape to every stored node typed `store:Order`. |
| `sh:property store:OrderCustomerShape ,` | Named property shape | Attaches the named rule `store:OrderCustomerShape`. The comma `,` means *"same subject and same predicate (`sh:property`), next object follows."* |
| `[ sh:path store:deliveredOn ; sh:maxCount 1 ; sh:datatype xsd:date ] .` | Inline blank-node shape | Square brackets `[ ... ]` create an anonymous property shape: `store:deliveredOn` may appear **at most once** (`maxCount 1`, notice no `minCount` so undelivered orders are allowed!) and if present must be a typed **`xsd:date`**. |
| `store:OrderCustomerShape a sh:PropertyShape ;` | **`sh:PropertyShape`** | A reusable named constraint rule for a single property path. |
| `sh:path store:placedBy ;` | Property path | Inspect the `store:placedBy` edge starting from each `store:Order`. |
| `sh:minCount 1 ; sh:maxCount 1 ;` | Cardinality | **Exactly one** customer is required (`>= 1` and `<= 1`). |
| `sh:class store:Customer .` | Class check | The object at the end of `store:placedBy` must actually be typed `store:Customer`! |

---

## 8.3 The SHACL Validation Flow & Four Canonical Violations

![SHACL Validation Flow and Open vs Closed World](assets/diagrams/08-shacl-validation-flow.svg)

To see SHACL in action, look at the companion test dataset **[Newly Created Adaptation]** [examples/06-store-bad-orders.ttl](examples/06-store-bad-orders.ttl) — **[Specification Only — Not Executed]** — constructed to exhibit all four violations shown in `shot367.jpg`:

```turtle
@prefix xsd:      <http://www.w3.org/2001/XMLSchema#> .
@prefix store:    <https://store.example/ns#> .
@prefix order:    <https://store.example/order/> .
@prefix customer: <https://store.example/customer/> .
@prefix import:   <https://store.example/import/> .
@prefix giftcard: <https://store.example/giftcard/> .

customer:maria   a store:Customer .
import:sam       a store:Customer .
giftcard:GC-7781 a store:GiftCard .

# Violation 1: Two customers on one order -> placedBy sh:maxCount 1
order:42 a store:Order ;
  store:placedBy customer:maria , import:sam ;
  store:deliveredOn "2026-10-23"^^xsd:date .

# Violation 2: Missing customer -> placedBy sh:minCount 1
order:43 a store:Order ;
  store:deliveredOn "2026-10-24"^^xsd:date .

# Violation 3: Non-date literal -> deliveredOn sh:datatype xsd:date
order:44 a store:Order ;
  store:placedBy customer:maria ;
  store:deliveredOn "last Tuesday" .

# Violation 4: Non-customer object -> placedBy sh:class store:Customer
order:45 a store:Order ;
  store:placedBy giftcard:GC-7781 ;
  store:deliveredOn "2026-10-25"^^xsd:date .
```

### Expected Validation Report (`shot367.jpg`)

| Order | Property | Violated Constraint | Why It Failed |
|---|---|---|---|
| `order:42` | `placedBy` | `sh:maxCount 1` | Two customers (`customer:maria`, `import:sam`) are stored—instead of silently merging them via `owl:sameAs`! |
| `order:43` | `placedBy` | `sh:minCount 1` | Customer is missing—under closed-world validation, missing *is* a violation! |
| `order:44` | `deliveredOn` | `sh:datatype` | `"last Tuesday"` is a plain string, not `xsd:date`. |
| `order:45` | `placedBy` | `sh:class` | `giftcard:GC-7781` is not a `store:Customer`—catching the exact bug RDFS silently blessed in Ch. 6! |

### Anatomy of One Validation Result (`shot367.jpg`)

So either **a person** or **an AI agent** can fix bad data systematically, SHACL emits structured fields for every violation (excerpt of one result node from `shot367.jpg`):

```text
sh:focusNode   order:45 ;                  # WHICH record failed
sh:resultPath  store:placedBy ;            # WHICH property had the problem
sh:value       giftcard:GC-7781 ;          # WHAT bad value was found
sh:sourceShape store:OrderCustomerShape .  # WHICH rule was violated
```

---

## 8.4 Open World (OWL) vs. Closed World (SHACL)

The single most important comparison in the W3C stack (`shot371.jpg`, `[t=29:26]`–`[t=30:05]`):

| Dimension | OWL Inference *(Chapter 7)* | SHACL Validation *(Chapter 8)* |
|---|---|---|
| **Job** | **Works out new facts** | **Checks the data you have** |
| **World assumption** | **Open world:** missing might just be unknown | **Closed world:** if it is not stored, it is a violation |
| **Example: `order:43` (no customer)** | No error (customer "might just be unknown") | **Violation:** `placedBy · sh:minCount 1` |
| **Example: `order:42` (two customers)** | Infers `customer:maria owl:sameAs import:sam` | **Violation:** `placedBy · sh:maxCount 1` |
| **Example: `order:45` (gift card as customer)** | RDFS/OWL range infers `GC-7781 a Customer` | **Violation:** `placedBy · sh:class store:Customer` |

**Run BOTH in practice (`[t=30:05]`):** SHACL guards the integrity of stored records; OWL reasons out new facts from them. Neither replaces the other.

---

## 8.5 Common Mistakes and Limitations

- **Using SHACL *after* RDFS/OWL inference without thinking:** If you run RDFS range inference *first*, `giftcard:GC-7781` gets inferred as `store:Customer`—hiding the violation from SHACL's `sh:class` check! Validate the **stored data as-is** (Step 07 Action 2).
- **Forgetting `sh:targetClass` (or missing `a store:Order`):** A SHACL shape silently passes if no node matches its target selector.
- **Over-constraining optional fields:** Notice `deliveredOn` has `sh:maxCount 1` *without* `sh:minCount 1` in `shot355.jpg`—because brand-new orders haven't been delivered yet!

### Connection to Previous Chapters

**Chapters 6 and 7** gave us **RDFS/OWL inference**, which revealed two major gaps for data quality (RDFS trusts bad inputs like `giftcard:GC-7781`, and OWL treats missing data as "unknown" and merges duplicate IRIs). **Chapter 8 (Step 07)** finishes the W3C semantic stack by adding **SHACL** closed-world validation. Now, in **Chapter 9 (Step 08)**, we wire this entire stack into a live **5-step AI agent grounding loop**.

---

## Exercises — Chapter 8 **[Newly Created Adaptation]**

**Exercise 8.1 — Author a SHACL Shape for Products**
Write a complete Turtle SHACL shape file (including `@prefix` declarations) called `store:ProductShape` targeting `store:Product` that enforces:
1. Every product must have **exactly one** `store:price` of datatype `xsd:decimal`.
2. Every product may have **at most one** `schema:merchantReturnDays` of datatype `xsd:integer`.
3. Every product must have **at least one** `store:category` pointing to a node of class `store:ProductCategory`.

Then identify which constraint fails for:
- `prod:1` missing `store:price`
- `prod:2` having `store:price "free"`
- `prod:3` having `schema:merchantReturnDays 30 , 60`
