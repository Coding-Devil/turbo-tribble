# Configuration Entities ⚙️

**Prefix**: `cfg:`

## What's Modeled Here

Configuration parameters for network functions:
- YANG-based config models
- Parameter types and values
- Configuration schemas

## Key Classes

- `cfg:CfgParam` — A single configuration parameter

## Properties

- `cfg:hasConfig` — Links an NF to its configuration parameters
- `cfg:hasType` — Parameter type (uri, count, duration, etc.)
- `cfg:yangType` — YANG data type (string, uint32, boolean, etc.)

## Why This Matters

Network functions are highly configurable. This module helps you:
- Track what parameters each NF uses
- Validate configuration against schemas
- Audit configuration changes
- Generate documentation

## Example

```turtle
cfg:amf-max-sessions a cfg:CfgParam ;
  rdfs:label "Maximum Concurrent Sessions" ;
  cfg:hasType "count" ;
  cfg:yangType "uint32" .

core:amf-bangalore-01 cfg:hasConfig cfg:amf-max-sessions .
```

## Connected To

- **CoreNetworkEntities** via `cfg:hasConfig` — NFs have configuration

## Future Extensions

- `cfg:defaultValue` — Default parameter values
- `cfg:validation` — Validation rules (min/max ranges)
- `cfg:appliedAt` — Timestamp of last configuration change
- `cfg:configVersion` — Version tracking
