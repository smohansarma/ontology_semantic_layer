# Chapter 5 — RDF, Triples, IRIs, and SPARQL

**Skill Step:** `04-encode-rdf-triples-and-iris` ([04-encode-rdf-triples-and-iris.md](file:///home/mohan/.agents/skills/ontology-semantic-layer/steps/04-encode-rdf-triples-and-iris.md))
**Video Evidence Cited in Skill:** `[t=20:57]` (`shot252.jpg`), `[t=21:16]` (`shot256.jpg`), `[t=21:27]`, `[t=21:49]` (`shot262.jpg`)

## Learning Objectives

After completing this chapter, you will be able to:

1. Explain what **RDF** is and represent facts as **subject–predicate–object triples**.
2. Read and write **IRIs** and **prefixes/namespaces** to eliminate bare, ambiguous labels.
3. Attach **typed literals** (such as `xsd:date`) to data values and explain why types matter.
4. Read a complete **Turtle** document line by line.
5. Read and write a basic **SPARQL `SELECT`** query to look up RDF facts by IRI.

---

## 5.1 RDF Fundamentals: Subject, Predicate, Object

**RDF** (Resource Description Framework) is one popular W3C standard for building a knowledge graph (`shot262.jpg`). Its core idea is radical simplicity: **every fact is a three-part sentence called a triple**, ending with a period (`.`):

```text
SUBJECT      PREDICATE          OBJECT
(a thing)    (a relationship)   (another thing, OR a typed value)
```

Think of your domain graph from Chapter 3: every arrow connecting two nodes (`Customer —places→ Order`) and every attribute (`Order —deliveredOn→ 2026-10-23`) becomes one triple:

- `order:42` → `store:placedBy` → `customer:maria`
- `order:42` → `store:contains` → `bundle:winter-1`
- `order:42` → `store:deliveredOn` → `"2026-10-23"^^xsd:date` *(a value, not a thing — `shot252.jpg`)*

![RDF Triple Graph and Prefix Expansion](assets/diagrams/05-rdf-triple-graph.svg)

---

## 5.2 IRIs and Namespaces: One Global Name Per Thing

In `shot256.jpg`, the source talk makes a callback to **Linnaeus (1758)**: biologists invented one shared Latin name (*Homo sapiens*) for every species so scientists worldwide wouldn't confuse regional nicknames.

RDF does the same thing using **IRIs** (Internationalized Resource Identifiers)—web-style unique names. Because writing full URLs on every line is tedious, Turtle lets you declare short **prefixes** (namespaces) at the top of the file:

| Short Prefixed Name | Expands To Full IRI (`shot256.jpg`) |
|---|---|
| `customer:maria` | `https://store.example/customer/maria` |
| `store:deliveredOn` | `https://store.example/ns#deliveredOn` |
| `schema:Product` | `https://schema.org/Product` |

> **Important Skill Caveat (`[t=21:27]`):** One IRI always denotes one thing, **but two different IRIs from two different systems can still refer to the same real-world thing** (for example, `customer:maria` and an old import record `import:maria_old`). You will see how dangerous that becomes with OWL in Chapter 7.

*(Note: `store.example` is a documentation placeholder domain, just like `example.com`.)*

---

## 5.3 Typed Literals

When the **object** of a triple is a raw value (a date, number, or string) rather than another entity node, RDF calls it a **literal**. Bare text like `"last Tuesday"` or `"2026-10-23"` does not tell a computer whether it is a greeting, a filename, or a calendar date.

In Turtle, you attach a datatype using `^^` and the XML Schema namespace (`xsd:`):

```text
"2026-10-23"^^xsd:date
```

- `"2026-10-23"` is the lexical value (in ISO 8601 format).
- `^^` means *"has datatype"*.
- `xsd:date` expands to `http://www.w3.org/2001/XMLSchema#date`.

*(Later, in Chapter 8, SHACL checks this exact datatype to catch messy strings like `"last Tuesday"`.)*

---

## 5.4 Complete Turtle Example (Line-by-Line Explanation)

**[Source Skill Material + Adaptation]** **[Specification Only — Not Executed]**
Below is the complete standalone file [examples/01-store-facts.ttl](examples/01-store-facts.ttl). Every prefix used anywhere in the file is explicitly declared at the top—unlike condensed slide excerpts, this file has no undeclared prefixes.

```turtle
# Complete RDF/Turtle Instance Facts (Chapter 5 / Skill Step 04)
@prefix xsd:      <http://www.w3.org/2001/XMLSchema#> .
@prefix schema:   <https://schema.org/> .
@prefix store:    <https://store.example/ns#> .
@prefix order:    <https://store.example/order/> .
@prefix customer: <https://store.example/customer/> .
@prefix bundle:   <https://store.example/bundle/> .
@prefix item:     <https://store.example/item/> .

# Core instance triples shown in Skill shot252.jpg
order:42 store:placedBy customer:maria .
order:42 store:contains bundle:winter-1 .
order:42 store:deliveredOn "2026-10-23"^^xsd:date .

# Extended instance triples supporting Chapters 6-7 (adaptation)
bundle:winter-1 store:contains item:42-1 .
item:42-1 a store:Jacket .
order:42 a store:Order .
customer:maria a store:Customer .

# Link using reused schema.org term (adaptation combining Step 03 + Step 04)
store:Clothing schema:merchantReturnDays 30 .
```

### Line-by-Line Breakdown

| Line(s) | Syntax | Plain-English Explanation |
|---|---|---|
| `# ...` | Comment | Anything after `#` is ignored by RDF parsers; written for humans. |
| `@prefix xsd: <...> .` | Prefix declaration | Registers the short prefix `xsd:` for XML Schema datatypes. Note the `<angle brackets>` and trailing period `.`. |
| `@prefix schema: ...` .. `@prefix item: ...` | Namespace declarations | Registers prefixes for reused `schema.org` terms, store schema terms (`#`), and instance families (`/`). |
| `order:42 store:placedBy customer:maria .` | Object triple | Order 42 was placed by customer Maria. |
| `order:42 store:contains bundle:winter-1 .` | Object triple | Order 42 contains the winter bundle `winter-1`. |
| `order:42 store:deliveredOn "2026-10-23"^^xsd:date .` | Datatype triple | Order 42 was delivered on the typed calendar date 2026-10-23. |
| `bundle:winter-1 store:contains item:42-1 .` | Object triple | The winter bundle contains individual item `42-1` (used for transitive chains in Ch. 7). |
| `item:42-1 a store:Jacket .` | Type triple | In Turtle, lowercase **`a`** is a built-in shorthand for `rdf:type` (*"is an instance of"*). |
| `order:42 a store:Order .` / `customer:maria a store:Customer .` | Type triples | Explicitly records entity classes (also needed for SHACL targeting in Ch. 8). |
| `store:Clothing schema:merchantReturnDays 30 .` | Adaptation triple | Uses the Step 03 reused property; in Turtle, bare integer `30` is shorthand for `"30"^^xsd:integer`. |

> **Source Discipline Note:** The original slide `shot252.jpg` omits `@prefix` lines for `store:`, `order:`, `customer:`, and `bundle:` to fit on screen. Those declarations are added here so the file is syntactically complete.

---

## 5.5 Querying RDF with SPARQL `SELECT`

Once your facts are stored as RDF triples, you look them up with **SPARQL** (pronounced *"sparkle"*, `shot262.jpg`). Think of SPARQL as **SQL for graphs**: instead of joining table columns, you write a triple pattern containing variables prefixed with `?`.

**[Source Skill Material]** **[Specification Only — Not Executed]** ([examples/02-find-delivery-date.rq](examples/02-find-delivery-date.rq)):

```sparql
PREFIX order: <https://store.example/order/>
PREFIX store: <https://store.example/ns#>

SELECT ?date
WHERE {
  order:42 store:deliveredOn ?date .
}
# Expected result against 01-store-facts.ttl:
# ?date = "2026-10-23"^^xsd:date
```

### Line-by-Line Breakdown

1. `PREFIX order: <...>` / `PREFIX store: <...>` — SPARQL's version of `@prefix` (notice: **no `@`** and **no trailing period**!).
2. `SELECT ?date` — Tells the query engine which variable(s) to return in the answer table.
3. `WHERE { order:42 store:deliveredOn ?date . }` — Matches any triple in the graph whose subject is `order:42` and predicate is `store:deliveredOn`, binding whatever object it finds to `?date`.
4. **Expected result** *(conceptual—not executed here)*: `"2026-10-23"^^xsd:date` (shown as `"2026-10-23"` in `shot262.jpg`).

> **Execution Prerequisite Note:** Actually executing this query requires a SPARQL engine/triplestore (see **Glossary & References — External Tool Prerequisites**). In the source skill, Step 04 is classified as an `unverifiable` specification template with no shipped query runner.

---

## 5.6 Common Mistakes and Limitations

- **Forgetting trailing periods in Turtle:** Every `@prefix` line and triple statement needs a `.` at the end.
- **Confusing Turtle `@prefix` with SPARQL `PREFIX`:** Turtle uses `@prefix x: <...> .` (with `@` and `.`); SPARQL uses `PREFIX x: <...>` (no `@`, no `.`).
- **Using bare strings for dates or numbers:** `"2026-10-23"` without `^^xsd:date` is treated as plain text rather than a calendar date.
- **Omitting `@prefix` declarations:** Copy-pasting slide fragments directly into a parser fails if prefixes like `customer:` or `bundle:` aren't declared.
- **Expecting RDF alone to deduce new facts:** RDF lets you *store and look up* facts by name (`shot262.jpg`). It does **not** know that a `Jacket` is `Clothing` yet.

### Connection to Previous Chapters

**Chapter 3 (Step 02)** sketched the graph; **Chapter 4 (Step 03)** aligned shared terms like `schema:Product`. **Chapter 5 (Step 04)** encodes those concepts as formal, globally named **RDF triples** queryable via **SPARQL**. Next, **Chapter 6 (Step 05)** teaches **RDFS**, which adds rules *one level up* so a reasoner can infer implicit types automatically.

---

## Exercises — Chapter 5 **[Newly Created Adaptation]**

**Exercise 5.1 — Write Complete Turtle & a SPARQL Query**
Extend the e-commerce store facts with a **new order `order:99`** placed by a **new customer `customer:alex`**, containing **`bundle:rain-1`**, delivered on **November 2, 2026**, where **`bundle:rain-1`** contains **`item:99-1`** (typed as `store:Raincoat`).
1. Write a **complete Turtle snippet** including all necessary `@prefix` declarations.
2. Write a **complete SPARQL `SELECT` query** (including `PREFIX` lines) that finds **who placed `order:99`**.
3. State what exact value you expect `?customer` to bind to (note: conceptual answer, not executed).
