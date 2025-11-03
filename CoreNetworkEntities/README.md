# Core Network Entities 📡

**Prefix**: `core:`

## What's Modeled Here

5G Core Network Functions (NFs) — the heart of your telecom infrastructure:
- **AMF** (Access and Mobility Management Function)
- **SMF** (Session Management Function)
- **UDM** (Unified Data Management)
- **UDR** (Unified Data Repository)
- **NRF** (Network Repository Function)

## Key Classes

- `core:NetworkFunction` — Base class for all NFs
- `core:CoreNF` — 5G-specific NF (subclass)
- `core:AMF`, `core:SMF`, `core:UDM`, `core:UDR`, `core:NRF` — Specific 5G functions

## Properties

- `core:runsOn` — Links an NF to the Kubernetes cluster where it's deployed

## Why This Matters

This is **what your network actually does**. Each NF has a specific role in managing subscribers, sessions, and mobility. This module lets you track:
- Which NFs are deployed where
- How they relate to infrastructure (K8s clusters)
- Their configuration, telemetry, and resource needs

## Example

```turtle
core:amf-bangalore-01 a core:AMF ;
  rdfs:label "AMF Instance 01" ;
  core:runsOn k8s:cluster-blr-prod .
```

## Connected To

- **KubernetesEntities** via `core:runsOn` — NFs run on K8s clusters
- **ConfigEntities** via `cfg:hasConfig` — NFs have configuration parameters
- **TelemetryEntities** via `tele:emittedBy` — NFs emit metrics and alarms
- **CoreDimensioningEntities** via `dim:hasDimension` — NFs have resource requirements

## Future Extensions

- IMS Network Functions (PCSCF, SCSCF, ICSCF)
- RAN functions (CU, DU)
- Edge computing functions (MEC)
