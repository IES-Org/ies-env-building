import os

# Specify the directory containing the .sparql files
directory = "/Users/simonshapiro/ies-building/tests/unit/mustrd_tests/sparql/new_queries"

# Loop through all files in the directory
for filename in os.listdir(directory):
    # Check if the file has a .sparql extension
    if filename.endswith(".sparql"):
        # Construct the full file path
        filepath = os.path.join(directory, filename)
        # Open and read the file
        with open(filepath, "r") as f:
            sparql_query = f.read()
            # Print the content to the console
            print(f"--- Query from {filename} ---")
            print(sparql_query)
            print("-" * (len(filename) + 20))
