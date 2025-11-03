# Geographical Entities 🌍

**Prefix**: `geo:`

## What's Modeled Here

A complete hierarchical model of physical locations where telecom infrastructure lives:
- **GeoEntity** — Abstract superclass for all geographical entities
- **Countries** — Top-level political boundaries (ISO 3166 standard)
- **Regions** — States, provinces, or operational regions within countries
- **Sites** — Specific facility locations (campuses, offices)
- **DataCenters** — Physical areas housing racks, servers, and network equipment

## Key Classes

### Class Hierarchy
```
geo:GeoEntity (abstract base)
  ├── geo:Country     (e.g., India, USA, Finland)
  ├── geo:Region      (e.g., Karnataka, California, Uusimaa)
  ├── geo:Site        (e.g., Bangalore Campus, Santa Clara)
  └── geo:DataCenter  (e.g., DC-01, DC-East)
```

All classes are **mutually disjoint** (enforced via OWL axiom).

## Object Properties

### Hierarchical Containment

- **`geo:hasRegion`** — Country → Region
  - *InverseFunctional, Asymmetric, Irreflexive*
  - One region belongs to exactly one country
  
- **`geo:hasSite`** — Region/Country → Site
  - *InverseFunctional, Asymmetric, Irreflexive*
  - Flexible: Site can belong to Region OR directly to Country
  - Enables operators to skip "Region" if not needed
  
- **`geo:hasDataCenter`** — Site → DataCenter
  - *InverseFunctional, Asymmetric, Irreflexive*
  - One data center belongs to exactly one site

## Data Properties

- **`geo:hasGeoDetails`** — Stores GeoJSON information
  - Type: `xsd:string` (Functional property)
  - Can contain: polygons (boundaries), LAT/LONG coordinates, elevation, etc.
  - Enables spatial queries and mapping

## Why This Matters

Geography is the **foundation layer** for the entire ontology:
1. **Spatial modeling** — GeoJSON enables map visualizations
2. **Flexible hierarchy** — Adapt to different operator structures
3. **OWL semantics** — Proper constraints prevent modeling errors
4. **Natural Earth integration** — Standard country boundaries from ISO 3166

Everything else (Kubernetes clusters, network functions) anchors to this geographical foundation.

## Example

### Hierarchical Model
```turtle
# Country
geo:india a geo:Country ;
  rdfs:label "India" ;
  geo:hasGeoDetails "{\"type\":\"Polygon\",\"coordinates\":[...]}"^^xsd:string .

# Region within country
geo:karnataka a geo:Region ;
  rdfs:label "Karnataka" .

geo:india geo:hasRegion geo:karnataka .

# Site within region
geo:site-bangalore a geo:Site ;
  rdfs:label "Bangalore Campus" ;
  geo:hasGeoDetails "{\"type\":\"Point\",\"coordinates\":[77.5946,12.9716]}"^^xsd:string .

geo:karnataka geo:hasSite geo:site-bangalore .

# DataCenter within site
geo:dc-blr-01 a geo:DataCenter ;
  rdfs:label "Bangalore DC-01" ;
  geo:hasGeoDetails "{\"type\":\"Point\",\"coordinates\":[77.5950,12.9720]}"^^xsd:string .

geo:site-bangalore geo:hasDataCenter geo:dc-blr-01 .
```

### Flexible: Skip Region (Direct Country → Site)
```turtle
geo:usa a geo:Country ;
  rdfs:label "United States" .

geo:site-sv a geo:Site ;
  rdfs:label "Silicon Valley Campus" .

# Direct link, no region needed
geo:usa geo:hasSite geo:site-sv .
```

## OWL Semantics (Advanced)

This module uses sophisticated OWL 2 DL features:

- **InverseFunctional**: Each region/site/datacenter has exactly one parent
- **Asymmetric**: If Country X has Region Y, then Y cannot have X
- **Irreflexive**: A country cannot contain itself
- **AllDisjointClasses**: Countries, Regions, Sites, and DataCenters are mutually exclusive

These constraints are **automatically enforced** by OWL reasoners (HermiT, Pellet).

## Connected To

- **KubernetesEntities** via `k8s:locatedIn` — Clusters are deployed at sites or datacenters
- **DatacenterEntities** — Physical racks/servers exist in DataCenters

## GeoJSON Integration

Use standard GeoJSON format for `geo:hasGeoDetails`:

- **Point**: `{"type":"Point","coordinates":[lon,lat]}`
- **Polygon**: `{"type":"Polygon","coordinates":[[[lon,lat],...]]}`
- **Data source**: Natural Earth via https://datahub.io/core/geo-countries
