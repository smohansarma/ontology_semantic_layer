# 05-add-rdfs-classes-and-inference — Add RDFS subclass hierarchies and domain/range rules so a reasoner can infer implicit types

## Preconditions

- Instance facts are encoded as RDF triples.

## Actions

1. Define class hierarchies with `rdfs:subClassOf` (still written as triples, one level up from instances to kinds of things) so a policy attached to a parent class applies to all narrower classes:
   ```turtle
   # Fact
   item:42-1 a store:Jacket .

   # Rules
   store:Jacket rdfs:subClassOf store:Outerwear .
   store:Outerwear rdfs:subClassOf store:Clothing .

   # Reasoner infers:
   # => item:42-1 a store:Clothing .
   ```
2. Declare `rdfs:domain` and `rdfs:range` to specify what classes sit on each side of a relationship:
   ```turtle
   # Fact
   order:42 store:placedBy customer:maria .

   # Rules
   store:placedBy rdfs:domain store:Order .
   store:placedBy rdfs:range store:Customer .

   # Reasoner infers:
   # => customer:maria a store:Customer .
   # (and by domain: order:42 a store:Order .)
   ```
3. **Do not treat RDFS as validation.** The reasoner trusts whatever facts it receives: given `order:45 store:placedBy giftcard:GC-7781 .`, RDFS raises no error and instead concludes `giftcard:GC-7781 a store:Customer .` (`[t=23:54]`–`[t=24:09]`).

## Success criteria

An RDFS reasoner derives `item:42-1 a store:Clothing .` from `Jacket → Outerwear → Clothing` and derives class membership from `rdfs:domain`/`rdfs:range`, with each conclusion traceable to its input facts and rule.

## Caveats

RDFS concludes, it does not check data quality (`[t=24:09]`). Also RDFS cannot express disjoint classes, inverse properties, transitive chains, or functional (at-most-one) cardinality — add OWL for those (`[t=24:35]`).

## Evidence

- [t=23:02] ![frame](../references/frames/shot276.jpg) — "1 classes & subclasses (rdfs:subClassOf); 2 domain & range (rdfs:domain · rdfs:range)"
- [t=23:38] ![frame](../references/frames/shot283.jpg) — "item:42-1 a store:Jacket . store:Jacket rdfs:subClassOf store:Outerwear . store:Outerwear rdfs:subClassOf store:Clothing . => item:42-1 a store:Clothing ."
- [t=23:50] ![frame](../references/frames/shot286.jpg) — "order:42 store:placedBy customer:maria . store:placedBy rdfs:domain store:Order . store:placedBy rdfs:range store:Customer . => customer:maria a store:Customer ."
- [t=24:10] ![frame](../references/frames/shot293.jpg) — "CONCLUDES · DOESN'T CHECK: order:45 store:placedBy giftcard:GC-7781 . => giftcard:GC-7781 a store:Customer ."
