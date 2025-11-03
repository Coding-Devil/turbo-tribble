# Software Entities 💻

**Prefix**: `sw:`

## What's Modeled Here

Software architecture of network functions:
- **Microservices** — Individual service components
- **Components** — Reusable software modules
- **API Endpoints** — REST/gRPC interfaces
- **Protocols** — Communication protocols (HTTP/2, SBI, N1/N2)

## Key Classes

- `sw:MicroService` — A microservice (e.g., AMF user plane handler)
- `sw:Component` — Reusable software component
- `sw:ApiEndpoint` — API endpoint exposed by a service
- `sw:Protocol` — Communication protocol

## Properties

- `sw:implements` — Links an NF to its constituent microservices

## Why This Matters

5G NFs are composed of multiple microservices. This module helps you:
- Understand internal NF architecture
- Map APIs between services
- Track service dependencies
- Document protocols used

## Example

```turtle
sw:amf-registration-service a sw:MicroService ;
  rdfs:label "AMF Registration Handler" .

core:amf-bangalore-01 sw:implements sw:amf-registration-service .
```

## Future Extensions

- `sw:exposesApi` — Link microservices to their API endpoints
- `sw:dependsOn` — Service dependency graph
- `sw:version` — Software version tracking
- `sw:usesProtocol` — Protocol usage per service
