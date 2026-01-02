
import os
import rdflib

def process_file_content(file_path, content):
    """
    This is a placeholder function to process the content of a single file.
    Add your file processing logic here.
    """
    # For example, you could print the file path and the first 100 characters
    # print(f"Processing {file_path}...")
    # print(content[:100])
    MUST = rdflib.Namespace("https://mustrd.com/model/") 
    g = rdflib.Graph()
    g.parse(data=content, format="turtle")
    for s, query in g.subject_objects(MUST.queryText):
        break
    only_name = file_path.split(".")[0].split("/")[-1]
    filename = only_name + ".sparql"
    query = "prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>\n" + query
    with open(filename, "w") as f:
        f.write(query)
    print(filename, query, len(g))

def process_directory(directory_path):
    """
    Reads all files in the specified directory and calls a function to process each one.
    """
    print(f"Starting to process files in: {directory_path}")
    for item_name in os.listdir(directory_path):
        full_path = os.path.join(directory_path, item_name)

        # Check if it is a file and not a directory
        if os.path.isfile(full_path):
            try:
                with open(full_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                process_file_content(full_path, content)
            except UnicodeDecodeError:
                print(f"Could not read file (not UTF-8 text): {full_path}")
            except Exception as e:
                print(f"Error processing file {full_path}: {e}")
    print("Finished processing all files.")

if __name__ == "__main__":
    # --- IMPORTANT ---
    # Change this to the directory you want to process
    target_directory = "tests/unit/mustrd_tests" 
    # -----------------
    
    if not os.path.isdir(target_directory):
        print(f"Error: Directory not found at '{target_directory}'")
    else:
        process_directory(target_directory)
