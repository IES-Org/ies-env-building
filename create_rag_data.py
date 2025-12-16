import json
from rdflib import Graph, Namespace
from rdflib.plugins.sparql import prepareQuery

# Note: You will need to install sentence-transformers for this script to work.
# You can install it by running: pip install sentence-transformers
try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    print("SentenceTransformers library not found.")
    print("Please install it by running: pip install sentence-transformers")
    exit()

def create_rag_data():
    """
    Loads the building ontology, extracts labels for HeatingSystem and Fuel types,
    generates embeddings for them, and saves the data to a JSON file.
    """
    # --- 1. Setup ---
    ontology_file = "src/ontology/ies-building1.ttl"
    output_file = "rag_data.json"
    
    print(f"Loading ontology from {ontology_file}...")
    g = Graph()
    try:
        g.parse(ontology_file, format="turtle")
    except FileNotFoundError:
        print(f"Error: Ontology file not found at '{ontology_file}'")
        print("Please ensure the path is correct and the script is run from the project root.")
        return
        
    print("Ontology loaded successfully.")

    building = Namespace("http://ies.data.gov.uk/ontology/ies-building1#")

    # --- 2. Load Embedding Model ---
    # Using a pre-trained model suitable for sentence embeddings.
    # This model will be downloaded on the first run.
    print("Loading embedding model (all-MiniLM-L6-v2)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("Model loaded.")

    # --- 3. Define SPARQL Queries ---
    # Query for all subclasses of HeatingSystem and their labels
    heating_system_query_str = """
    SELECT DISTINCT ?class ?label
    WHERE {
        ?class rdfs:subClassOf* building:HeatingSystem .
        ?class rdfs:label ?label .
    }
    """

    # Query for all energy sources
    fuel_query_str = """
    SELECT DISTINCT ?stuff ?label
    WHERE {
        ?class rdfs:subClassOf* building:EnergySource .
        ?stuff a ?class ;
               rdfs:label ?label .
    }
    """

    heating_system_query = prepareQuery(heating_system_query_str, initNs={"building": building, "rdfs": "http://www.w3.org/2000/01/rdf-schema#"})
    fuel_query = prepareQuery(fuel_query_str, initNs={"building": building, "rdfs": "http://www.w3.org/2000/01/rdf-schema#"})

    # --- 4. Execute Queries and Generate Embeddings ---
    rag_data = []
    items_to_process = {}

    print("Querying for Heating Systems...")
    for row in g.query(heating_system_query):
        items_to_process[str(row.label)] = str(row['class'])

    print("Querying for Fuel types...")
    for row in g.query(fuel_query):
        items_to_process[str(row.label)] = str(row['stuff'])

    print(f"Found {len(items_to_process)} unique labels to process.")

    if items_to_process:
        labels = list(items_to_process.keys())
        uris = list(items_to_process.values())

        print("Generating embeddings...")
        # The model.encode method can process a list of strings efficiently
        embeddings = model.encode(labels)
        print("Embeddings generated.")

        for label, uri, embedding in zip(labels, uris, embeddings):
            rag_data.append({
                "uri": uri,
                "label": label,
                "embedding": embedding.tolist() # Convert numpy array to list for JSON serialization
            })

    # --- 5. Save to JSON ---
    print(f"Saving RAG data to {output_file}...")
    with open(output_file, 'w') as f:
        json.dump(rag_data, f, indent=2)

    print("\nDone.")
    print(f"The RAG data has been saved to '{output_file}'.")
    print("Each entry contains a 'uri', 'label', and its corresponding 'embedding'.")


if __name__ == "__main__":
    create_rag_data()
