# Network Ontology 🌐

> A modular OWL 2 ontology for modeling 5G Core Network infrastructure, from geography to Kubernetes to telemetry.

## 🎯 What's This?

This ontology lets you model and query the complete stack of a telecom core network:
- Where things are deployed (sites, regions)
- What infrastructure they run on (data centers, Kubernetes clusters)
- What network functions do (AMF, SMF, UDM, etc.)
- How they're configured and monitored
- How they're dimensioned and scaled

Think of it as a knowledge graph blueprint for your entire 5G core deployment.

---

## 📂 Repository Structure

```
cn-ontology/
├── prefixes.ttl                    # Shared namespace definitions
├── GeographicalEntities/           # Countries, regions, sites
├── DatacenterEntities/             # Racks, servers, switches, routers
├── CoreNetworkEntities/            # 5G NFs (AMF, SMF, UDM, etc.)
├── KubernetesEntities/             # Clusters, pods, containers
├── TelemetryEntities/              # Metrics, KPIs, alarms, logs
├── ConfigEntities/                 # YANG-based configuration parameters
├── SoftwareEntities/               # Microservices, APIs, protocols
├── CoreDimensioningEntities/       # CPU, memory, storage requirements
├── shacl/                          # Validation rules (keep us honest)
├── sparql/                         # Example queries
└── seed/                           # Sample data to get you started
```

Each module folder has its own README explaining what it models.

---

## 🚀 Quick Start

### For Visitors
1. Check `prefixes.ttl` to see all namespace definitions
2. Browse individual module folders to understand the domain model
3. Look at `seed/seed_examples.ttl` for a complete working example
4. Try the queries in `sparql/` to see cross-module relationships

### For Contributors
1. Read `CONTRIBUTING.md` for coding standards
2. Open modules in **Protégé** (recommended editor)
3. Use **HermiT reasoner** to validate consistency
4. Test your changes against SHACL constraints in `shacl/`

---

## 🔗 How Modules Connect

The magic happens through these minimal cross-module links:

```
Site → Cluster → NetworkFunction → Config/Telemetry/Dimensions
 (geo)    (k8s)       (core)          (cfg/tele/dim)
```

- `k8s:locatedIn` — Links clusters to geographic sites
- `core:runsOn` — Links network functions to K8s clusters
- `cfg:hasConfig` — Links NFs to their configuration
- `tele:emittedBy` — Links telemetry to its source NF
- `dim:hasDimension` — Links NFs to their resource requirements

---

## 🛠️ Tooling

| Tool | Purpose |
|------|---------|
| **Protégé** | Visual editor for OWL ontologies |
| **HermiT** | Reasoner for consistency checking |
| **GraphDB** | Triple store for production deployment |
| **SHACL** | Shape validation (quality gates) |
| **Apache Jena Riot** | CLI validator for Turtle syntax |

---

## 📋 Before You Merge

- [ ] All `.ttl` files parse without errors
- [ ] HermiT reports ontology is consistent
- [ ] SHACL validation passes on your test data
- [ ] You've updated relevant README files

---

## 🔍 Example SPARQL Query

Traverse the complete stack from geography to network functions:

```sparql
PREFIX geo:  <http://com.nokia.core/ontology/geo#>
PREFIX k8s:  <http://com.nokia.core/ontology/k8s#>
PREFIX core: <http://com.nokia.core/ontology/core#>
PREFIX cfg:  <http://com.nokia.core/ontology/cfg#>
PREFIX tele: <http://com.nokia.core/ontology/tele#>

# Find all NFs with their location and telemetry
SELECT ?country ?datacenter ?cluster ?nf ?cfg ?tele
WHERE {
  ?country a geo:Country ;
           geo:hasRegion ?region .
  ?region geo:hasSite ?site .
  ?site geo:hasDataCenter ?datacenter .
  ?cluster a k8s:Cluster ; k8s:locatedIn ?datacenter .
  ?nf a core:NetworkFunction ; core:runsOn ?cluster .
  OPTIONAL { ?nf cfg:hasConfig ?cfg . }
  OPTIONAL { ?tele tele:emittedBy ?nf . }
}
```

---

## 📚 Namespaces

- **Base IRI**: `http://com.nokia.core/ontology/`
- **Prefixes**: `geo#`, `dc#`, `core#`, `k8s#`, `tele#`, `cfg#`, `sw#`, `dim#`

All prefixes are defined in `prefixes.ttl` — import this first in your tools.

---

## 🤝 Contributing

Branch naming: `feature/<module>-<short-description>`

See `CONTRIBUTING.md` for detailed guidelines.

---

## 📖 Further Reading

- **OWL 2 Primer**: https://www.w3.org/TR/owl2-primer/
- **Turtle Syntax**: https://www.w3.org/TR/turtle/
- **SHACL**: https://www.w3.org/TR/shacl/
- **GraphDB Docs**: https://graphdb.ontotext.com/documentation/
