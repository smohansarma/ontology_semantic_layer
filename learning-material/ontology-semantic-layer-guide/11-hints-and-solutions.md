# Hints & Solutions

> **[Newly Created Adaptation]** Every exercise and capstone solution in this file is newly authored for learning purposes. All Turtle, SPARQL, SHACL, and SQL solutions are **specification templates**—they have **not** been executed against an RDF/OWL/SHACL engine or live database in this environment.

---

# Part A — Hints (Read Before Looking at Part B)

- **Hint — Exercise 1.1:** Ask yourself: *How many agents/teams share the data, and do they disagree on word meanings?* (`SKILL.md`, `[t=35:50]`)
- **Hint — Exercise 2.1:** Good competency questions can be answered *yes/no*, *a date*, or *an amount*—not open-ended essays. Check words like `refund`, `damaged`, `delivered`, or `value`.
- **Hint — Exercise 3.1:** Remember: **class** = kind of thing (`ReturnRequest`), **relationship** = arrow (`requests`), **attribute** = value/date (`requestedOn`). Ask which team owns truth for each field.
- **Hint — Exercise 4.1:** Match domains directly from Chapter 4: barcodes → GS1; clinical terms → SNOMED; banking/loans → FIBO; generic product return days → `schema.org`; company-specific clearance rules → custom local rule.
- **Hint — Exercise 5.1:** Declare `@prefix xsd:`, `store:`, `order:`, `customer:`, `bundle:`, `item:`. Use `^^xsd:date` for `"2026-11-02"`. Remember SPARQL uses `PREFIX` (no `@`, no `.`).
- **Hint — Exercise 6.1:** Walk `rdfs:subClassOf` upward one step at a time until you reach `Product`. Remember `rdfs:domain` types the **subject** and `rdfs:range` types the **object**—even when the object is a coupon!
- **Hint — Exercise 7.1:** Think of the 4 axioms from `shot316.jpg`–`shot329.jpg`: disjoint (cannot overlap), inverse (reverse arrow), transitive (walk chains), functional (at most one → triggers `owl:sameAs` without `owl:differentFrom`).
- **Hint — Exercise 8.1:** Use `sh:minCount 1` + `sh:maxCount 1` for "exactly one," `sh:maxCount 1` alone for "at most one," and `sh:minCount 1` alone for "at least one." Remember `sh:datatype` for literals vs. `sh:class` for entity nodes.
- **Hint — Exercise 9.1:** `25 days ago` vs. a **14-day** window means **expired** (11 days past deadline). Reuse the `JOIN shipping s ON s.order_id = o.order_id` query pattern from Chapter 9.
- **Hint — Capstone Project:** Follow Steps `01` → `08` mechanically. Remember to declare `@prefix owl:`, `@prefix rdfs:`, `@prefix sh:`, `@prefix xsd:`, and your `store:` / instance prefixes cleanly in each file.

---

# Part B — Complete Solutions

## Solution — Exercise 1.1
1. **(A) Simpler solution sufficient.** Only one bot, one table, one unambiguous metric—a simple SQL query or tool suffices.
2. **(B) Full semantic layer justified.** Multiple systems and AI agents share data with conflicting definitions of key business terms (`delivered`, `cancelled`, `returnable`).
3. **(A) Simpler solution sufficient.** Renaming the column or creating a SQL view solves the clarity issue without ontology infrastructure.

---

## Solution — Exercise 2.1
1. **Sample competency questions:**
   - *"Can customer X receive a partial refund for damaged item Y?"*
   - *"Was gift card GC-101 used to pay for order #42?"*
   - *"How many days remain to submit a damage claim on item Y?"*
2. **Ambiguous terms & conflicts:**
   - **`refund amount`:** Support team thinks *item price paid*; Finance thinks *item price minus discounts, tax, and shipping*. → **Authoritative definition:** net amount collected for the item excluding shipping *(Finance Billing system)*.
   - **`damaged`:** Warehouse thinks *box crushed before dispatch*; Customer Support thinks *product arrived unusable*. → **Authoritative definition:** customer-reported defect received at doorstep within claim window *(Returns system + courier `delivered_at`)*.

---

## Solution — Exercise 3.1
1. **New classes:** `ReturnRequest`, `Refund`. **Subclass chain:** `PartialRefund → Refund → FinancialTransaction`.
2. **Relationships:**
   - `ReturnRequest —forItem→ Product`
   - `Customer —submits→ ReturnRequest`
   - `Refund —settles→ ReturnRequest`
3. **Attributes & discovery pass:**
   - `requestedOn` (*bottom-up* from `returns` table column; authoritative: `Returns system`).
   - `refundWindowDays` (*top-down* from policy experts; authoritative: company return policy rules in the ontology).

---

## Solution — Exercise 4.1
1. **GS1** — global barcode identifiers. Local rule still needed for store pricing/category.
2. **Custom local term/rule** — company-specific clearance policy (`schema:merchantReturnDays` could hold the number `7`, *but* the clearance eligibility rule itself is local).
3. **SNOMED** — clinical concept hierarchy (`viral pneumonia → pneumonia → lung disease`). Local clinic workflow rules still sit on top.
4. **FIBO** — banking/finance loan & mortgage taxonomy. Local underwriting rules still sit on top.
5. **`schema.org` (`schema:merchantReturnDays`)** — directly matches days from delivery date. Local subclass rule (`Jacket ⊂ Clothing`) is still required to link specific product types.

---

## Solution — Exercise 5.1
```turtle
@prefix xsd:      <http://www.w3.org/2001/XMLSchema#> .
@prefix store:    <https://store.example/ns#> .
@prefix order:    <https://store.example/order/> .
@prefix customer: <https://store.example/customer/> .
@prefix bundle:   <https://store.example/bundle/> .
@prefix item:     <https://store.example/item/> .

order:99      store:placedBy    customer:alex .
order:99      store:contains    bundle:rain-1 .
order:99      store:deliveredOn "2026-11-02"^^xsd:date .
bundle:rain-1 store:contains    item:99-1 .
item:99-1     a                 store:Raincoat .
```

```sparql
PREFIX order: <https://store.example/order/>
PREFIX store: <https://store.example/ns#>

SELECT ?customer
WHERE {
  order:99 store:placedBy ?customer .
}
```
**Expected conceptual binding:** `?customer = customer:alex` (`<https://store.example/customer/alex>`). *(Not executed in this environment.)*

---

## Solution — Exercise 6.1
1. **Implicit types for `item:77-2`:** `store:Shoes`, `store:Footwear`, and `store:Product` (in addition to its asserted `store:RunningShoes`).
2. **Implicit types from `shipment:S1 store:hasCarrier coupon:SAVE10 .`:**
   - `shipment:S1 a store:Shipment .` *(via `rdfs:domain`)*
   - `coupon:SAVE10 a store:Carrier .` *(via `rdfs:range`)*
3. **Why this is a problem:** RDFS silently accepts the dirty data and misclassifies a discount coupon as a shipping carrier instead of flagging an error—proving RDFS concludes rather than validates.

---

## Solution — Exercise 7.1
1. **Inverse property:** `store:ships owl:inverseOf store:shippedFrom .`
2. **Transitive property:** `store:packedInside a owl:TransitiveProperty .`
3. **Disjoint classes:** An OWL reasoner flags a **logical contradiction** (unsatisfiable/inconsistent graph) because `item:55` cannot be both `GiftCard` and `Clothing`.
4. **Functional property surprise:** Without a guard, OWL infers `tracking:AAA owl:sameAs tracking:BBB .` (No Unique Name Assumption). Guard against merging distinct tracking numbers by asserting `tracking:AAA owl:differentFrom tracking:BBB .` (and validate stored cardinality with SHACL).

---

## Solution — Exercise 8.1
```turtle
@prefix sh:     <http://www.w3.org/ns/shacl#> .
@prefix xsd:    <http://www.w3.org/2001/XMLSchema#> .
@prefix schema: <https://schema.org/> .
@prefix store:  <https://store.example/ns#> .

store:ProductShape a sh:NodeShape ;
  sh:targetClass store:Product ;
  sh:property
    [ sh:path store:price ;
      sh:minCount 1 ; sh:maxCount 1 ;
      sh:datatype xsd:decimal ] ,
    [ sh:path schema:merchantReturnDays ;
      sh:maxCount 1 ;
      sh:datatype xsd:integer ] ,
    [ sh:path store:category ;
      sh:minCount 1 ;
      sh:class store:ProductCategory ] .
```
- `prod:1` (missing `store:price`): violates **`sh:minCount 1`** on `store:price`.
- `prod:2` (`store:price "free"`): violates **`sh:datatype xsd:decimal`** on `store:price`.
- `prod:3` (`schema:merchantReturnDays 30 , 60`): violates **`sh:maxCount 1`** on `schema:merchantReturnDays`.

---

## Solution — Exercise 9.1
1. **Question:** Maria asks *"Can I still return the shoes too?"*
2. **Tool call:** `returnWindow(item: item:42-2, order: order:42) # typed: Shoes`
   *(Tool-argument guardrail: verify `item:42-2` actually belongs to Maria's authenticated account/order so the LLM doesn't pass a wrong `order_id` or wrong item!)*
3. **Ontology reasoner:** Resolves `order:42 → bundle/item` via transitive `contains`, infers `item:42-2 a store:Footwear` via `rdfs:subClassOf`, and retrieves rule: `Return within 14 days / counts from: delivery date`.
4. **Deterministic SQL:**
   ```sql
   SELECT s.delivered_at
   FROM orders o
   JOIN shipping s ON s.order_id = o.order_id
   WHERE o.order_id = 42;
   -- -> delivered_at = 2026-10-23 (25 days ago)
   ```
5. **Answer + Receipt:** *"No — the 14-day return window for shoes expired 11 days ago."*
   ```text
   RECEIPT
   rule    Footwear · 14 days
   dates   delivered 25 days ago
   tables  orders, shipping
   answer  expired (11 days past window)
   ```

---

## Solution — Capstone Project (Warranty & Returns)

1. **Step 01 — Competency Questions & Scope:**
   - *"Is my headphones warranty still active?"*
   - *"Which electronics item is covered under order #101?"*
   - Disambiguation: `delivered` = courier doorstep arrival (`shipping.delivered_at`, **not** `warehouse_dispatched_at`); `warranty start date` = courier delivery date (**not** `orders.purchased_at`).
   - Full semantic layer justified because multiple systems, dashboards, and agents share these conflicting definitions.
2. **Step 02 — Hybrid Graph:**
   - Classes: `Customer`, `Order`, `Bundle`, `Product`, `WarrantyClaim`; chain: `Headphones → AudioDevice → Electronics → Product`.
   - Properties: `places`, `contains`, `deliveredOn`, `forItem`, `claimDate`.
   - Rule: `Electronics warranty = 12 months from delivery date`.
   - Mappings: `purchased_at` → `Orders system`; `delivered` → `Shipping system (shipping.delivered_at)`.
   - Human verification: review LLM-extracted chat terms (e.g., merging slang `"cans"` / `"earbuds"` only if experts approve).
3. **Step 03 — Shared Vocabulary:** Reuse `schema:Product` for generic products; note `schema.org` alone does not state `Headphones ⊂ Electronics`, so the 12-month warranty rule is not derivable without local RDFS/OWL rules.
4. **Step 04 — Complete RDF + SPARQL:**
   ```turtle
   @prefix xsd:      <http://www.w3.org/2001/XMLSchema#> .
   @prefix store:    <https://store.example/ns#> .
   @prefix order:    <https://store.example/order/> .
   @prefix customer: <https://store.example/customer/> .
   @prefix bundle:   <https://store.example/bundle/> .
   @prefix item:     <https://store.example/item/> .

   order:101        store:placedBy    customer:priya .
   order:101        store:contains    bundle:audio-kit .
   order:101        store:deliveredOn "2026-06-15"^^xsd:date .
   bundle:audio-kit store:contains    item:101-1 .
   item:101-1       a                 store:Headphones .
   ```
   ```sparql
   PREFIX order: <https://store.example/order/>
   PREFIX store: <https://store.example/ns#>
   SELECT ?date WHERE { order:101 store:deliveredOn ?date . }
   ```
5. **Step 05 — RDFS Rules:**
   ```turtle
   @prefix rdfs:  <http://www.w3.org/2000/01/rdf-schema#> .
   @prefix store: <https://store.example/ns#> .

   store:Headphones  rdfs:subClassOf store:AudioDevice .
   store:AudioDevice rdfs:subClassOf store:Electronics .
   store:Electronics rdfs:subClassOf store:Product .
   store:placedBy    rdfs:domain     store:Order .
   store:placedBy    rdfs:range      store:Customer .
   ```
   Inferred types for `item:101-1`: `store:AudioDevice`, `store:Electronics`, `store:Product`.
6. **Step 06 — OWL Axioms & Guard:**
   ```turtle
   @prefix owl:      <http://www.w3.org/2002/07/owl#> .
   @prefix store:    <https://store.example/ns#> .
   @prefix customer: <https://store.example/customer/> .
   @prefix import:   <https://store.example/import/> .

   store:Electronics owl:disjointWith store:Clothing .
   store:contains    a owl:TransitiveProperty .
   store:placedBy    a owl:FunctionalProperty .
   # Guard ONLY if confirmed distinct:
   customer:priya owl:differentFrom import:priya_legacy .
   ```
   Without `owl:differentFrom`, OWL infers `customer:priya owl:sameAs import:priya_legacy .`—potentially merging two accounts silently. *(Note: here, confirm with humans first whether `priya_legacy` really is Priya or a different customer!)*
7. **Step 07 — SHACL Shape:**
   ```turtle
   @prefix sh:    <http://www.w3.org/ns/shacl#> .
   @prefix xsd:   <http://www.w3.org/2001/XMLSchema#> .
   @prefix store: <https://store.example/ns#> .

   store:WarrantyClaimShape a sh:NodeShape ;
     sh:targetClass store:WarrantyClaim ;
     sh:property
       [ sh:path store:forItem ;
         sh:minCount 1 ; sh:maxCount 1 ;
         sh:class store:Electronics ] ,
       [ sh:path store:claimDate ;
         sh:maxCount 1 ;
         sh:datatype xsd:date ] .
   ```
8. **Step 08 — 5-Step Agent Grounding Trace:**
   - **Question:** *"Is my headphones warranty still active?"*
   - **Tool call:** `warrantyWindow(item: item:101-1, order: order:101)`
   - **Reasoner:** Transitive `contains` finds `item:101-1` inside `order:101`; `rdfs:subClassOf` types it as `Electronics` → rule: `12 months from delivery date`.
   - **SQL:** `SELECT s.delivered_at FROM orders o JOIN shipping s ON s.order_id = o.order_id WHERE o.order_id = 101;` → `2026-06-15`.
   - **Answer + Receipt:** *"Yes — 6 months left on your warranty."*
     ```text
     RECEIPT
     rule    Electronics · 12 months
     dates   delivered 6 months ago
     tables  orders, shipping
     answer  6 months left
     ```
