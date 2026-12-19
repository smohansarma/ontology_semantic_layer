# 06-add-owl-axioms-and-guard-sameas — Fill RDFS's four expressiveness gaps with OWL axioms while guarding against owl:sameAs merges

## Preconditions

- RDF facts and RDFS subclass/domain/range triples are defined.

## Actions

1. Add the four OWL rules as triples to resolve the gaps RDFS cannot express:
   - **Disjoint classes** (kinds that never overlap — flags contradictions if one item is typed as both):
     ```turtle
     store:Jacket owl:disjointWith store:Shoes .
     ```
   - **Inverse properties** (connects systems storing either direction):
     ```turtle
     store:places owl:inverseOf store:placedBy .
     customer:maria store:places order:42 .
     # Reasoner infers:
     # => order:42 store:placedBy customer:maria .
     ```
   - **Transitive properties** (walks chains such as order → bundle → item):
     ```turtle
     store:contains a owl:TransitiveProperty .
     order:42 store:contains bundle:winter-1 .
     bundle:winter-1 store:contains item:42-1 .
     # Reasoner infers:
     # => order:42 store:contains item:42-1 .
     ```
   - **Functional properties** (at most one object per subject):
     ```turtle
     store:placedBy a owl:FunctionalProperty .
     ```
2. **Guard against OWL's two surprises** (`[t=27:18]`–`[t=28:00]`):
   - **No Unique Name Assumption**: if `order:42 store:placedBy customer:maria .` and `order:42 store:placedBy import:sam .` are both present, `owl:FunctionalProperty` does **not** raise an error — it infers `customer:maria owl:sameAs import:sam .` (potentially leaking Maria's order to Sam!).
   - **Open World Assumption**: missing isn't false; it just hasn't been said yet. An order with no customer produces no OWL error.
   - To treat two distinct customer IRIs as a contradiction instead of merging them, assert:
     ```turtle
     customer:maria owl:differentFrom import:sam .
     ```

## Success criteria

Disjoint, inverse, transitive, and functional axioms are declared, inferred chains/inverses are accounted for, and identity-separation (`owl:differentFrom`) or SHACL validation is planned wherever `owl:sameAs` could silently merge distinct records.

## Caveats

Never blindly trust inferred `owl:sameAs` links across messy imports or multi-system data; OWL assumes no unique names and an open world (`[t=27:41]`).

## Evidence

- [t=26:12] ![frame](../references/frames/shot316.jpg) — "store:Jacket owl:disjointWith store:Shoes ."
- [t=26:31] ![frame](../references/frames/shot321.jpg) — "store:places owl:inverseOf store:placedBy . customer:maria store:places order:42 . => order:42 store:placedBy customer:maria ."
- [t=26:46] ![frame](../references/frames/shot326.jpg) — "store:contains a owl:TransitiveProperty . order:42 store:contains bundle:winter-1 . bundle:winter-1 store:contains item:42-1 . => order:42 store:contains item:42-1 ."
- [t=26:56] ![frame](../references/frames/shot329.jpg) — "store:placedBy a owl:FunctionalProperty ."
- [t=27:36] ![frame](../references/frames/shot340.jpg) — "order:42 store:placedBy customer:maria . order:42 store:placedBy import:sam . => customer:maria owl:sameAs import:sam ."
- [t=27:50] ![frame](../references/frames/shot344.jpg) — "Open world assumption: Missing isn't false. It just hasn't been said yet. IF STORED (IT ISN'T): customer:maria owl:differentFrom import:sam"
