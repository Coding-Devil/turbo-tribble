import os
import requests

# Set your GraphDB URL here or via environment variable
GRAPHDB_URL = os.environ.get("GRAPHDB_URL")
REPO_NAME = os.environ.get("REPO_NAME")
BASE_GRAPH = "http://com.nokia.core/ontology"

# List of (file, named graph) tuples
files_to_upload = [
    ("prefixes.ttl", f"{BASE_GRAPH}/base"),
    ("GeographicalEntities/GeographicalEntities.ttl", f"{BASE_GRAPH}/geo"),
    ("DatacenterEntities/DatacenterEntities.ttl", f"{BASE_GRAPH}/dc"),
    ("CoreNetworkEntities/CoreNetworkEntities.ttl", f"{BASE_GRAPH}/core"),
    ("KubernetesEntities/KubernetesEntities.ttl", f"{BASE_GRAPH}/k8s"),
    ("TelemetryEntities/TelemetryEntities.ttl", f"{BASE_GRAPH}/tele"),
    ("ConfigEntities/ConfigEntities.ttl", f"{BASE_GRAPH}/cfg"),
    ("SoftwareEntities/SoftwareEntities.ttl", f"{BASE_GRAPH}/sw"),
    ("CoreDimensioningEntities/CoreDimensioningEntities.ttl", f"{BASE_GRAPH}/dim"),
    ("shacl/core_shapes.ttl", f"{BASE_GRAPH}/shapes"),
]

def upload_file(file_path, graph_uri):
    endpoint = f"{GRAPHDB_URL}/repositories/{REPO_NAME}/statements"
    params = {"context": f"<{graph_uri}>"}
    headers = {"Content-Type": "application/x-turtle"}
    try:
        with open(file_path, "rb") as f:
            data = f.read()
        response = requests.post(endpoint, params=params, headers=headers, data=data)
        print(f"📦 {file_path} → <{graph_uri}> HTTP:{response.status_code}")
        if response.status_code not in [204, 200]:
            print(f"❌ Error uploading {file_path}: {response.text}")
    except Exception as e:
        print(f"❌ Could not upload {file_path}: {e}")

if __name__ == "__main__":
    print(f"🚀 Uploading ontology files to GraphDB at {GRAPHDB_URL} (repo: {REPO_NAME})")
    for file_path, graph_uri in files_to_upload:
        if os.path.exists(file_path):
            upload_file(file_path, graph_uri)
        else:
            print(f"⚠️ File not found: {file_path}")
    print("✅ Done! Check your GraphDB Workbench.")