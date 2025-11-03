# SHACL Constraints 🛡️

**Purpose**: Data quality gates for the ontology

## What's Here

SHACL (Shapes Constraint Language) rules that validate your data against expected patterns.

## Current Constraints

### `core_shapes.ttl`

1. **NFDeploymentShape** — Every Network Function must run on at least one Kubernetes Cluster
   - Validates that `core:runsOn` is specified for all NFs
   
2. **CfgParamShape** — Every Configuration Parameter must have a type
   - Validates that `cfg:hasType` is specified for all config params

## Why This Matters

SHACL acts as a **quality gate**:
- Catches missing required properties
- Enforces cardinality constraints (min/max)
- Validates data types
- Ensures cross-module links are valid

Think of it as unit tests for your knowledge graph.

## Running Validation

### In GraphDB
1. Load `core_shapes.ttl` as a **shapes graph**
2. Run SHACL validation against your data graph
3. Review validation report for violations

### Using Command Line
```bash
# Using TopBraid SHACL
shaclvalidate -shapesfile shacl/core_shapes.ttl -datafile seed/seed_examples.ttl
```

## Adding New Constraints

When you add a new critical relationship, add a SHACL shape:

```turtle
# Example: Ensure all clusters have a location
k8s:ClusterLocationShape a sh:NodeShape ;
  sh:targetClass k8s:Cluster ;
  sh:property [
    sh:path k8s:locatedIn ;
    sh:minCount 1 ;
    sh:class geo:Site
  ] .
```

## Best Practices

- Keep constraints **minimal but meaningful**
- Document **why** each constraint exists
- Test constraints against both valid and invalid data
