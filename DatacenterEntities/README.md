# Datacenter Entities 🖥️

**Prefix**: `dc:`

## What's Modeled Here

Physical hardware infrastructure inside your data centers:
- Racks, servers, and storage
- Network devices (switches, routers)
- Physical and logical interfaces

## Key Classes

- `dc:Rack` — Physical rack housing equipment
- `dc:Server` — Compute server (bare metal or virtualized)
- `dc:Storage` — Storage arrays or volumes
- `dc:L2Switch` — Layer 2 switches
- `dc:Router` — Network routers
- `dc:PhysicalInterface` — Physical ports/NICs
- `dc:LogicalInterface` — VLANs, virtual interfaces

## Why This Matters

This is the bare-metal layer. Kubernetes nodes run on servers, which live in racks, connected by switches and routers. Understanding this layer helps with capacity planning and troubleshooting.

## Example

```turtle
dc:server-42 a dc:Server ;
  rdfs:label "Server 42" ;
  dc:inRack dc:rack-a01 .
```

## Future Extensions

You can add properties like:
- `dc:hasCapacity` — CPU, RAM, disk specs
- `dc:connectsTo` — Network topology between devices
- `dc:powerConsumption` — Energy metrics
