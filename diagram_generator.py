import argparse
import os
import re
import subprocess
import shutil

def parse_adoc_variables(filepath):
    """
    Parses an AsciiDoc file and extracts variables defined at the beginning.
    Variables are expected in the format: :variable_name: value
    """
    variables = {}
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                match = re.match(r"^:([a-zA-Z0-9_-]+):\s*(.*)$", line)
                if match:
                    key = match.group(1)
                    value = match.group(2).strip()
                    variables[key] = value
                else:
                    if variables:
                        break
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None
    return variables

def main():
    parser = argparse.ArgumentParser(description="Generate diagrams from AsciiDoc files and move them to a distribution directory.")
    parser.add_argument("--source_dir", required=True, help="Absolute path to the directory containing AsciiDoc files.")
    parser.add_argument("--dist_dir", required=True, help="Absolute path to the distribution directory.")
    parser.add_argument("--adoc_parser_path", default="/Users/simonshapiro/ies-building/adoc_parser.py",
                        help="Absolute path to the adoc_parser.py script.")
    parser.add_argument("--diagram_script_path", default="/Users/simonshapiro/dbt/0_Tooling/CommandLineTools/ontology_diagram_from_spec.py",
                        help="Absolute path to the ontology_diagram_from_spec.py script.")
    parser.add_argument("--supporting_ontology_path", default="common/src/ontology/ontology.ttl",
                        help="Path to the supporting ontology file.")
    parser.add_argument("--graph_path", default="src/ontology/ies-building1.ttl",
                        help="Path to the graph file.")
    parser.add_argument("--data_path", default="src/data/data.ttl",
                        help="Path to the data file.")

    args = parser.parse_args()

    # Ensure source and distribution directories exist
    if not os.path.isdir(args.source_dir):
        print(f"Error: Source directory not found: {args.source_dir}")
        return
    os.makedirs(args.dist_dir, exist_ok=True)

    # Find all .adoc files
    adoc_files = []
    for root, _, files in os.walk(args.source_dir):
        for file in files:
            if file.endswith(".adoc"):
                adoc_files.append(os.path.join(root, file))

    if not adoc_files:
        print(f"No .adoc files found in {args.source_dir}")
        return

    for adoc_file_path in adoc_files:
        print(f"\nProcessing {adoc_file_path}...")
        adoc_variables = parse_adoc_variables(adoc_file_path)
        if adoc_variables is None:
            continue

        try:
            with open(adoc_file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            diagram_lines = []
            for i, line in enumerate(lines):
                if "diagram_spec::" in line:
                    diagram_lines.append((i + 1, line.strip())) # Store line number (1-based) and content

            if not diagram_lines:
                print(f"No diagram specifications found in {adoc_file_path}")
            else:
                for line_num, line_content in diagram_lines:
                    print(f"  Generating diagram for line {line_num}: {line_content}")
                    command = [
                        "python",
                        args.adoc_parser_path,
                        adoc_file_path,
                        str(line_num),
                        "--diagram_script_path", args.diagram_script_path,
                        "--supporting_ontology_path", args.supporting_ontology_path,
                        "--graph_path", args.graph_path,
                        "--data_path", args.data_path
                    ]
                    try:
                        result = subprocess.run(command, check=True, capture_output=True, text=True)
                        print("    Subprocess Output (stdout):")
                        print(result.stdout)
                        if result.stderr:
                            print("    Subprocess Output (stderr):")
                            print(result.stderr)
                    except subprocess.CalledProcessError as e:
                        print(f"    Error generating diagram for {adoc_file_path} line {line_num}: {e}")
                        print(f"    Stdout: {e.stdout}")
                        print(f"    Stderr: {e.stderr}")
                    except FileNotFoundError:
                        print(f"    Error: adoc_parser.py not found at {args.adoc_parser_path}")

            # Move .adoc file to dist_dir, maintaining relative path structure
            relative_adoc_path = os.path.relpath(adoc_file_path, args.source_dir)
            dest_adoc_path = os.path.join(args.dist_dir, relative_adoc_path)
            os.makedirs(os.path.dirname(dest_adoc_path), exist_ok=True)
            shutil.copy2(adoc_file_path, dest_adoc_path)
            print(f"  Copied {adoc_file_path} to {dest_adoc_path}")

            # Move generated diagrams
            # This assumes adoc_parser.py places files in a structure relative to its CWD
            # and that imagesdir, puml_location, svg_location, generate_into are relative paths
            imagesdir = adoc_variables.get('imagesdir', '').strip('/')
            puml_location = adoc_variables.get('puml_location', '').strip('/')
            svg_location = adoc_variables.get('svg_location', '').strip('/')
            png_location = adoc_variables.get('generate_into', '').strip('/')

            # Define source and destination base directories for generated images
            # These are relative to the project root where adoc_parser.py is run
            # and need to be mapped to the dist_dir
            generated_base_source_dir = os.path.join(os.getcwd(), imagesdir)
            generated_base_dest_dir = os.path.join(args.dist_dir, imagesdir)

            # Copy generated files
            for loc in [puml_location, svg_location, png_location]:
                if loc:
                    source_dir = os.path.join(generated_base_source_dir, loc)
                    dest_dir = os.path.join(generated_base_dest_dir, loc)
                    if os.path.exists(source_dir) and os.path.isdir(source_dir):
                        os.makedirs(dest_dir, exist_ok=True)
                        for item in os.listdir(source_dir):
                            s = os.path.join(source_dir, item)
                            d = os.path.join(dest_dir, item)
                            if os.path.isfile(s):
                                shutil.copy2(s, d)
                                print(f"  Copied generated file {s} to {d}")
                            elif os.path.isdir(s):
                                shutil.copytree(s, d, dirs_exist_ok=True)
                                print(f"  Copied generated directory {s} to {d}")

        except Exception as e:
            print(f"Error processing {adoc_file_path}: {e}")

    print("\nDiagram generation and file movement complete.")

if __name__ == "__main__":
    main()
