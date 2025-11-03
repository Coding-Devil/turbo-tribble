# Kubernetes Entities ☸️

**Prefix**: `k8s:`

## What's Modeled Here

Container orchestration infrastructure:
- Kubernetes clusters
- Nodes, pods, containers
- Operators for lifecycle management

## Key Classes

- `k8s:Cluster` — A Kubernetes cluster (control plane + workers)
- `k8s:Node` — Worker node (VM or bare metal)
- `k8s:Pod` — Smallest deployable unit
- `k8s:Container` — Individual container within a pod
- `k8s:Operator` — Kubernetes operator managing application lifecycle

## Properties

- `k8s:locatedIn` — Links a cluster to a geographic site

## Why This Matters

Kubernetes is the deployment platform for cloud-native 5G. This module bridges:
- **Physical world** (geographic sites) ← `k8s:locatedIn`
- **Network functions** (what runs on K8s) → `core:runsOn`

Understanding your K8s topology helps with:
- Multi-cluster deployments
- Disaster recovery planning
- Resource allocation

## Example

```turtle
k8s:cluster-bangalore-prod a k8s:Cluster ;
  rdfs:label "Bangalore Production Cluster" ;
  k8s:locatedIn geo:site-bangalore-01 .
```

## Connected To

- **GeographicalEntities** via `k8s:locatedIn` — Clusters exist at physical sites
- **CoreNetworkEntities** via `core:runsOn` — NFs are deployed on clusters

## Future Extensions

- `k8s:hasNamespace` — Model K8s namespaces
- `k8s:storageClass` — Persistent volume management
- `k8s:ingressController` — Network ingress topology
