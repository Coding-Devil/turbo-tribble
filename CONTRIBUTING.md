## Branching
Use `feature/<module>-<short-desc>`.

## PR checklist
- [ ] TTLs serialize without errors (riot --validate or Protégé export OK)
- [ ] HermiT: ontology is consistent
- [ ] SHACL: `core_shapes.ttl` passes on test data
- [ ] If cross-module semantics changed, update documentation with examples

## Coding style
- OWL 2 (DL), Turtle only
- Use shared prefixes from `prefixes.ttl`
- Keep labels (`rdfs:label`) human-friendly
