
import json
import csv
from sentence_transformers import SentenceTransformer, util

def match_snippets():
    """
    Matches heating system descriptions from a text file to the ontology data,
    finds the best match based on embedding similarity, and saves the results to a CSV file.
    """
    # --- 1. Setup ---
    rag_data_file = "rag_data.json"
    snippets_file = "unique_mainheat_descriptions.txt"
    output_file = "matched_results.csv"

    print("Loading RAG data and snippets...")
    try:
        with open(rag_data_file, 'r') as f:
            rag_data = json.load(f)
        with open(snippets_file, 'r') as f:
            snippets = [line.strip() for line in f.readlines()]
    except FileNotFoundError as e:
        print(f"Error: Could not find a required file: {e.filename}")
        print("Please ensure that both 'rag_data.json' and 'unique_mainheat_descriptions.txt' exist.")
        return

    print("Data loaded successfully.")

    # --- 2. Load Embedding Model ---
    print("Loading embedding model (all-MiniLM-L6-v2)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("Model loaded.")

    # --- 3. Prepare Embeddings ---
    # Extract existing embeddings from the RAG data
    ontology_embeddings = [item['embedding'] for item in rag_data]

    # Generate new embeddings for the input snippets
    print(f"Generating embeddings for {len(snippets)} snippets...")
    snippet_embeddings = model.encode(snippets)
    print("Embeddings generated.")

    # --- 4. Find Best Matches ---
    results = []
    print("Finding the best match for each snippet...")

    # Compute cosine similarity between all snippet embeddings and all ontology embeddings
    # The result is a matrix where cosine_scores[i][j] is the similarity between snippet i and ontology label j
    cosine_scores = util.cos_sim(snippet_embeddings, ontology_embeddings)

    for i, snippet in enumerate(snippets):
        # Find the index of the highest score for the current snippet
        best_match_index = cosine_scores[i].argmax()
        best_match_score = cosine_scores[i][best_match_index].item()
        
        # Get the corresponding data from the RAG file
        best_match_label = rag_data[best_match_index]['label']
        best_match_uri = rag_data[best_match_index]['uri']

        results.append({
            "snippet": snippet,
            "matched_label": best_match_label,
            "matched_uri": best_match_uri,
            "similarity_score": best_match_score
        })

    print("Matching complete.")

    # --- 5. Save to CSV ---
    print(f"Saving results to {output_file}...")
    with open(output_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["snippet", "matched_label", "matched_uri", "similarity_score"])
        writer.writeheader()
        writer.writerows(results)

    print("\nDone.")
    print(f"The matched results have been saved to '{output_file}'.")

if __name__ == "__main__":
    match_snippets()
