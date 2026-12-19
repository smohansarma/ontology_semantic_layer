# 07-validate-data-with-shacl — Author SHACL shapes to validate stored data under a closed-world assumption and inspect violations

## Preconditions

- Expected classes, relationships, cardinalities, and literal datatypes are defined.

## Actions

1. Define a **SHACL** shape (also triples) stating what valid stored records must look like — which class it targets, which properties, cardinality, class membership, and datatype:
   ```turtle
   @prefix sh: <http://www.w3.org/ns/shacl#> .
   @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
   @prefix store: <https://store.example/ns#> .
   store:OrderShape a sh:NodeShape ;
     sh:targetClass store:Order ;
     sh:property store:OrderCustomerShape ,
       [ sh:path store:deliveredOn ; sh:maxCount 1 ;
         sh:datatype xsd:date ] .
   store:OrderCustomerShape a sh:PropertyShape ;
     sh:path store:placedBy ;
     sh:minCount 1 ; sh:maxCount 1 ;
     sh:class store:Customer .
   ```
2. Validate the **stored data as-is** (closed-world assumption: if it is not stored, it is a violation — `[t=29:37]`–`[t=29:45]`). Confirm it catches the four canonical errors shown in the report:
   - Two customers on one order (`order:42`): `placedBy · sh:maxCount 1`
   - Missing customer (`order:43`): `placedBy · sh:minCount 1`
   - Non-date literal such as `"last Tuesday"` (`order:44`): `deliveredOn · sh:datatype`
   - Non-customer value such as `giftcard:GC-7781` (`order:45`): `placedBy · sh:class`
3. Inspect each validation report entry for structured remediation by a human or agent:
   - `sh:focusNode` (e.g., `order:45`)
   - `sh:resultPath` (e.g., `store:placedBy`)
   - `sh:value` (e.g., `giftcard:GC-7781`)
   - `sh:sourceShape` (e.g., `store:OrderCustomerShape`)
4. **Run both OWL and SHACL in practice**: SHACL validates the stored data; OWL reasons out new facts from it (`[t=30:05]`).

## Success criteria

SHACL shapes validate stored records under closed-world semantics and emit structured reports identifying focus node, property path, offending value, and violated shape.

## Caveats

OWL (open-world inference) and SHACL (closed-world validation) solve different jobs; neither replaces the other (`[t=29:26]`–`[t=30:05]`).

## Evidence

- [t=28:42] ![frame](../references/frames/shot355.jpg) — "store:OrderShape a sh:NodeShape ; sh:targetClass store:Order ; sh:property store:OrderCustomerShape , [ sh:path store:deliveredOn ; sh:maxCount 1 ; sh:datatype xsd:date ] . store:OrderCustomerShape a sh:PropertyShape ; sh:path store:placedBy ; sh:minCount 1 ; sh:maxCount 1 ; sh:class store:Customer ."
- [t=29:22] ![frame](../references/frames/shot367.jpg) — "VALIDATION REPORT · STORE:ORDERSHAPE: order:42 placedBy · sh:maxCount 1; order:43 placedBy · sh:minCount 1; order:44 deliveredOn · sh:datatype; order:45 placedBy · sh:class; sh:focusNode order:45; sh:resultPath store:placedBy; sh:value giftcard:GC-7781; sh:sourceShape store:OrderCustomerShape"
- [t=29:45] ![frame](../references/frames/shot371.jpg) — "OWL Inference — works out new facts (open world: might just be unknown); SHACL Validation — checks the data you have (closed world)"
