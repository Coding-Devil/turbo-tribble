# Core Dimensioning Entities 📏

**Prefix**: `dim:`

## What's Modeled Here

Resource requirements and capacity planning for network functions:
- **CPU** requirements (cores, threads)
- **Memory** requirements (RAM, cache)
- **Storage** requirements (disk, persistent volumes)

## Key Classes

- `dim:Dimension` — Base class for all dimensions
- `dim:CpuDimension` — CPU requirements
- `dim:MemDimension` — Memory requirements
- `dim:StorageDimension` — Storage requirements

## Properties

- `dim:hasDimension` — Links an NF to its resource dimensions
- `dim:value` — Numeric value (e.g., 8, 16.5)
- `dim:unit` — Unit of measurement (cores, GB, TB)

## Why This Matters

Proper dimensioning is critical for:
- **Capacity planning** — How many instances can fit on a cluster?
- **Cost optimization** — Right-size your resources
- **Performance** — Avoid over/under-provisioning
- **Scaling decisions** — When to scale horizontally vs vertically

## Example

```turtle
dim:amf-cpu-requirement a dim:CpuDimension ;
  rdfs:label "AMF CPU Requirement" ;
  dim:value "8"^^xsd:decimal ;
  dim:unit "cores" .

core:amf-bangalore-01 dim:hasDimension dim:amf-cpu-requirement .
```

## Connected To

- **CoreNetworkEntities** via `dim:hasDimension` — NFs have resource requirements

## Future Extensions

- `dim:NetworkDimension` — Bandwidth requirements
- `dim:Throughput` — TPS (transactions per second)
- `dim:Latency` — Performance SLAs
- `dim:Subscribers` — Subscriber capacity
