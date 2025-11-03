# GraphDB Integration Guide 🗄️

> How to deploy this ontology to GraphDB with OWL reasoning and GitLab sync

---

## 📋 Overview

This guide covers:
1. Creating a GraphDB repository
2. Loading ontology modules
3. Enabling OWL reasoning
4. Using named graphs for module isolation
5. Synchronizing with GitLab

---

## 🎯 GraphDB Repository Setup

### Step 1: Create Repository

1. Open **GraphDB Workbench** → **Setup** → **Repositories**
2. Click **Create new repository**
3. Configure:

```
Repository ID: network-ontology
Repository type: GraphDB Repository
Ruleset: OWL-Horst (Optimized)
Enable context index: Yes
Reasoning: Enabled
```

**Why OWL-Horst?**
- Good balance between expressivity and performance
- Supports OWL 2 RL profile
- Fast for typical queries
- Alternative: **OWL-Max** for full OWL 2 reasoning (slower)

### Step 2: Configure Reasoning

In **Advanced** settings:
- ✅ Enable inference
- ✅ Enable consistency checking
- ✅ Enable RDFS reasoning
- ✅ Enable OWL reasoning

---

## 📦 Loading Ontology Modules

### Option A: Manual Load (Getting Started)

Load in this **exact order**:

```bash
# 1. Base prefixes and ontology declaration
prefixes.ttl → Named Graph: http://com.nokia.core/ontology/base

# 2. Module ontologies (order doesn't matter)
GeographicalEntities/GeographicalEntities.ttl → http://com.nokia.core/ontology/geo
DatacenterEntities/DatacenterEntities.ttl → http://com.nokia.core/ontology/dc
CoreNetworkEntities/CoreNetworkEntities.ttl → http://com.nokia.core/ontology/core
KubernetesEntities/KubernetesEntities.ttl → http://com.nokia.core/ontology/k8s
TelemetryEntities/TelemetryEntities.ttl → http://com.nokia.core/ontology/tele
ConfigEntities/ConfigEntities.ttl → http://com.nokia.core/ontology/cfg
SoftwareEntities/SoftwareEntities.ttl → http://com.nokia.core/ontology/sw
CoreDimensioningEntities/CoreDimensioningEntities.ttl → http://com.nokia.core/ontology/dim

# 3. SHACL constraints (as shapes graph)
shacl/core_shapes.ttl → http://com.nokia.core/ontology/shapes
```

**Via Workbench**:
- **Import** → **RDF** → Select file → Specify named graph → Import

**Via Command Line**:
```bash
curl -X POST \
  http://localhost:7200/repositories/network-ontology/statements \
  -H "Content-Type: application/x-turtle" \
  --data-binary @prefixes.ttl \
  -G --data-urlencode "context=http://com.nokia.core/ontology/base"
```

### Option B: Automated Load Script

Create a script `load_to_graphdb.sh` (example):

```bash
#!/bin/bash
REPO="http://localhost:7200/repositories/network-ontology/statements"

# Load base
curl -X POST $REPO -H "Content-Type: application/x-turtle" \
  --data-binary @prefixes.ttl \
  -G --data-urlencode "context=http://com.nokia.core/ontology/base"

# Load modules
for module in GeographicalEntities DatacenterEntities CoreNetworkEntities \
              KubernetesEntities TelemetryEntities ConfigEntities \
              SoftwareEntities CoreDimensioningEntities; do
  curl -X POST $REPO -H "Content-Type: application/x-turtle" \
    --data-binary @${module}/${module}.ttl \
    -G --data-urlencode "context=http://com.nokia.core/ontology/${module,,}"
done

echo "Ontology loaded successfully!"
```

---

## 🧠 OWL Reasoning Configuration

### Understanding Reasoning Levels

| Ruleset | OWL Support | Performance | Use Case |
|---------|-------------|-------------|----------|
| **RDFS-Plus** | None | Fastest | Basic graphs, no OWL needed |
| **OWL-Horst** | OWL 2 RL subset | Fast | **Recommended for DL commpliance.** |
| **OWL-Max** | Full OWL 2 | Slow | Development, validation |
| **OWL 2 RL** | OWL 2 RL profile | Medium | Standards-compliant RL |

### What Gets Inferred?

With **OWL-Horst**, GraphDB automatically infers:

1. **Class hierarchy**:
   ```turtle
   core:AMF rdfs:subClassOf core:CoreNF .
   core:CoreNF rdfs:subClassOf core:NetworkFunction .
   # Infers: core:AMF rdfs:subClassOf core:NetworkFunction
   ```

2. **Property chains** (if you add them):
   ```turtle
   # If you define: runsOn ∘ locatedIn → deployedAt
   ?nf core:runsOn ?cluster .
   ?cluster k8s:locatedIn ?site .
   # Infers: ?nf :deployedAt ?site
   ```

3. **Inverse properties** (if declared):
   ```turtle
   cfg:hasConfig owl:inverseOf cfg:configFor .
   # Automatic bidirectional links
   ```

### Testing Inference

Run this SPARQL query:

```sparql
# Find all NFs (including inferred subclass instances)
SELECT ?nf ?type WHERE {
  ?nf a core:NetworkFunction .
  ?nf a ?type .
}
```

Should return AMF, SMF instances even though they're declared as `core:AMF`, because `core:AMF rdfs:subClassOf core:NetworkFunction`.

---

## 📊 Named Graphs Strategy

### Why Named Graphs?

Each module lives in its own named graph, enabling:
- **Modular updates** — Update one module without reloading everything
- **Versioning** — Track module versions independently
- **Access control** — Restrict access per module (enterprise GraphDB)
- **GitLab sync** — Map 1:1 with repository structure

### Graph Structure

```
http://com.nokia.core/ontology/base        → prefixes.ttl
http://com.nokia.core/ontology/geo         → GeographicalEntities/
http://com.nokia.core/ontology/dc          → DatacenterEntities/
http://com.nokia.core/ontology/core        → CoreNetworkEntities/
http://com.nokia.core/ontology/k8s         → KubernetesEntities/
http://com.nokia.core/ontology/tele        → TelemetryEntities/
http://com.nokia.core/ontology/cfg         → ConfigEntities/
http://com.nokia.core/ontology/sw          → SoftwareEntities/
http://com.nokia.core/ontology/dim         → CoreDimensioningEntities/
http://com.nokia.core/ontology/shapes      → shacl/ (constraints)
```

### Querying Across Graphs

**Default**: Queries span all graphs
```sparql
SELECT * WHERE { ?s ?p ?o }  # Searches all named graphs
```

**Specific graph**:
```sparql
SELECT * WHERE {
  GRAPH <http://com.nokia.core/ontology/core> {
    ?nf a core:NetworkFunction .
  }
}
```

**Multiple graphs**:
```sparql
SELECT ?cluster ?nf WHERE {
  GRAPH <http://com.nokia.core/ontology/k8s> {
    ?cluster a k8s:Cluster .
  }
  GRAPH <http://com.nokia.core/ontology/core> {
    ?nf core:runsOn ?cluster .
  }
}
```

### Updating a Single Module

```bash
# 1. Clear old version
curl -X DELETE "http://localhost:7200/repositories/network-ontology/statements?context=http://com.nokia.core/ontology/core"

# 2. Load new version
curl -X POST \
  http://localhost:7200/repositories/network-ontology/statements \
  -H "Content-Type: application/x-turtle" \
  --data-binary @CoreNetworkEntities/CoreNetworkEntities.ttl \
  -G --data-urlencode "context=http://com.nokia.core/ontology/core"
```

---

## 🔄 GitLab CI/CD Synchronization

### Automated Sync on Commit

Create `.gitlab-ci.yml`:

```yaml
stages:
  - validate
  - deploy

# Stage 1: Validate Turtle syntax
validate_ontology:
  stage: validate
  image: stain/jena
  script:
    - find . -name "*.ttl" -print0 | xargs -0 -n1 riot --validate
  only:
    - main
    - merge_requests

# Stage 2: Deploy to GraphDB on main branch
deploy_to_graphdb:
  stage: deploy
  image: curlimages/curl:latest
  script:
    - chmod +x deploy_to_graphdb.sh
    - ./deploy_to_graphdb.sh
  only:
    - main
  environment:
    name: production
    url: http://graphdb.nokia.internal:7200
```

### Deployment Script

Create `deploy_to_graphdb.sh` (example):

```bash
#!/bin/bash
set -e

GRAPHDB_URL="${GRAPHDB_URL:-http://graphdb.nokia.internal:7200}"
REPO="network-ontology"
BASE_GRAPH="http://com.nokia.core/ontology"

echo "🚀 Deploying to GraphDB: $GRAPHDB_URL"

# Function to deploy a module
deploy_module() {
  local file=$1
  local graph=$2
  
  echo "📦 Deploying $file to graph $graph"
  
  # Clear existing graph
  curl -X DELETE "$GRAPHDB_URL/repositories/$REPO/statements?context=$graph" \
    -u admin:${GRAPHDB_PASSWORD}
  
  # Load new version
  curl -X POST "$GRAPHDB_URL/repositories/$REPO/statements" \
    -H "Content-Type: application/x-turtle" \
    --data-binary @"$file" \
    -G --data-urlencode "context=$graph" \
    -u admin:${GRAPHDB_PASSWORD}
}

# Deploy base prefixes
deploy_module "prefixes.ttl" "$BASE_GRAPH/base"

# Deploy each module
declare -A modules=(
  ["GeographicalEntities/GeographicalEntities.ttl"]="geo"
  ["DatacenterEntities/DatacenterEntities.ttl"]="dc"
  ["CoreNetworkEntities/CoreNetworkEntities.ttl"]="core"
  ["KubernetesEntities/KubernetesEntities.ttl"]="k8s"
  ["TelemetryEntities/TelemetryEntities.ttl"]="tele"
  ["ConfigEntities/ConfigEntities.ttl"]="cfg"
  ["SoftwareEntities/SoftwareEntities.ttl"]="sw"
  ["CoreDimensioningEntities/CoreDimensioningEntities.ttl"]="dim"
)

for file in "${!modules[@]}"; do
  deploy_module "$file" "$BASE_GRAPH/${modules[$file]}"
done

# Deploy SHACL shapes
deploy_module "shacl/core_shapes.ttl" "$BASE_GRAPH/shapes"

echo "✅ Deployment complete!"
```

### Selective Deployment (Smart Sync)

Only deploy changed modules:

```bash
#!/bin/bash
# Deploy only modified files in last commit

CHANGED_FILES=$(git diff --name-only HEAD~1 HEAD)

for file in $CHANGED_FILES; do
  if [[ $file == *"Entities/"*".ttl" ]]; then
    module=$(basename $(dirname $file))
    echo "🔄 Module $module changed, redeploying..."
    # Deploy logic here
  fi
done
```

---

## 🔍 SHACL Validation in GraphDB

### Enabling SHACL

GraphDB supports SHACL natively. Load shapes to a dedicated named graph:

```bash
curl -X POST "$GRAPHDB_URL/repositories/network-ontology/statements" \
  -H "Content-Type: application/x-turtle" \
  --data-binary @shacl/core_shapes.ttl \
  -G --data-urlencode "context=http://com.nokia.core/ontology/shapes"
```

### Running Validation

Via SPARQL (SHACLPlugin):

```sparql
PREFIX sh: <http://www.w3.org/ns/shacl#>

SELECT ?focusNode ?message WHERE {
  GRAPH <http://com.nokia.core/ontology/shapes> {
    ?shape a sh:NodeShape .
  }
  ?focusNode sh:conforms false ;
             sh:resultMessage ?message .
}
```

Or use GraphDB's **Validate** feature in the UI.

---

## 📈 Monitoring & Maintenance

### Health Checks

Add to CI:

```yaml
health_check:
  stage: validate
  script:
    - curl -f "$GRAPHDB_URL/repositories/network-ontology/health" || exit 1
```

### Query Performance Monitoring

```sparql
# Check inferred triple count
SELECT (COUNT(*) AS ?inferred) WHERE {
  ?s ?p ?o .
  FILTER EXISTS { ?s ?p ?o . BIND("inferred" AS ?inf) }
}
```

### Backup Strategy

```bash
# Weekly backup
curl -X GET "$GRAPHDB_URL/repositories/network-ontology/statements" \
  -H "Accept: application/x-trig" \
  > backup-$(date +%Y%m%d).trig
```

---

## 🎓 Best Practices

1. **Use named graphs** for all modules (not default graph)
2. **Version your named graphs**: `http://.../ontology/core/v1.0`
3. **Keep reasoning enabled** for dev, optional for production
4. **Monitor inference count** — too many inferences = slow queries
5. **Sync on merge to main** only, not on feature branches
6. **Test locally** before deploying to production GraphDB

---

## 🔗 Resources

- **GraphDB Documentation**: https://graphdb.ontotext.com/
- **SPARQL 1.1 Query**: https://www.w3.org/TR/sparql11-query/
- **SHACL Spec**: https://www.w3.org/TR/shacl/
- **OWL 2 Profiles**: https://www.w3.org/TR/owl2-profiles/
