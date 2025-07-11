
import argparse
import re
import subprocess

import os
import shutil

import rdflib

def parse_adoc_variables(filepath):
    """
    Parses an AsciiDoc file and extracts variables defined at the beginning.
    Variables are expected in the format: :variable_name: value
    """
    variables = {}
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                # AsciiDoc variables are typically at the start of the file
                # and follow the pattern :key: value
                match = re.match(r"^:([a-zA-Z0-9_-]+):\s*(.*)$", line)
                if match:
                    key = match.group(1)
                    value = match.group(2).strip()
                    variables[key] = value
                else:
                    # Stop parsing once we encounter a line that's not a variable definition
                    # This assumes variables are defined contiguously at the top
                    if variables: # Only break if we've already found some variables
                        break
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None
    return variables

def main():
    parser = argparse.ArgumentParser(description="Parse AsciiDoc file for variables.")
    parser.add_argument("filepath", help="Absolute path to the AsciiDoc file.")
    parser.add_argument("line_number", type=int, help="Line number to extract content from.")
    parser.add_argument("--diagram_script_path", default="/Users/simonshapiro/dbt/0_Tooling/CommandLineTools/ontology_diagram_from_spec.py",
                        help="Absolute path to the ontology_diagram_from_spec.py script.")
    parser.add_argument("--supporting_ontology_path", default="common/src/ontology/ontology.ttl",
                        help="Path to the supporting ontology file.")
    parser.add_argument("--graph_path", default="src/ontology/ies-building1.ttl",
                        help="Path to the graph file.")
    parser.add_argument("--data_path", default="src/data/data.ttl",
                        help="Path to the data file.")

    args = parser.parse_args()

    adoc_variables = parse_adoc_variables(args.filepath)

    if adoc_variables is not None:
        print("AsciiDoc Variables:")
        print(adoc_variables)

    line_content = None
    # Read and print the content of the specified line
    try:
        with open(args.filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            if 0 < args.line_number <= len(lines):
                line_content = lines[args.line_number - 1].strip()
                print(f"\nContent of line {args.line_number}:")
                print(line_content)
            else:
                print(f"\nError: Line number {args.line_number} is out of range.")
    except FileNotFoundError:
        print(f"\nError: File not found at {args.filepath}")
    except Exception as e:
        print(f"\nAn error occurred while reading the line: {e}")

    if adoc_variables and line_content:
        generate_diagram_command(adoc_variables, line_content, args)

    
def get_base_diagram_name_from_specification(diagram_spec_path):
    spec = rdflib.Graph()
    spec.parse(diagram_spec_path, format="turtle")
    SPEC = rdflib.Namespace("http://ies.data.gov.uk/diagram-specification/")
    specification = spec.value(predicate=rdflib.RDF.type, object=SPEC.DiagramSpecification)
    if specification == None:
        return ""
    else:
        diagram_base = spec.value(subject=specification, predicate=SPEC.outputTo)
    return diagram_base

def generate_diagram_command(adoc_variables, line_content, args):
    # Expected line content format: diagram_spec::{diagram_specs}/filename.ttl
    diagram_specs_path = adoc_variables.get('diagram_specs', '')
    if not diagram_specs_path:
        print("\nError: 'diagram_specs' variable not found in AsciiDoc file.")
        return

    # Replace the {diagram_specs} placeholder with its actual value
    processed_line_content = line_content.replace("diagram_spec::", "").replace(f"{{diagram_specs}}", diagram_specs_path.rstrip('/'))
    print(f"{processed_line_content=}")

    full_diagram_spec_path = processed_line_content
    print(f"Full Diagram Spec Path: {full_diagram_spec_path}")
    command = (
        f'python "{args.diagram_script_path}" ' +
        f'-supporting_ontology "{args.supporting_ontology_path}" ' +
        f'--graph "{args.graph_path}" ' +
        f'-data "{args.data_path}" ' +
        f'--diagram_spec "{full_diagram_spec_path}"'
    )
    print(f"\nGenerated Diagram Command:\n{command}")
        
    # Get the output paths from adoc_variables
    base_diagram_name = get_base_diagram_name_from_specification(full_diagram_spec_path)
    puml_output_path = adoc_variables.get("imagesdir", "") + adoc_variables.get('puml_location', '')
    svg_output_path = adoc_variables.get("imagesdir", "") + adoc_variables.get('svg_location', '')
    png_output_path = adoc_variables.get("imagesdir", "") + adoc_variables.get('generate_into', '') # Assuming generate_into is for PNG

    run_command_as_subprocess(command, base_diagram_name, puml_output_path, svg_output_path, png_output_path, diagram_specs_path, adoc_variables)

def run_command_as_subprocess(command, base_diagram_name, puml_output_path, svg_output_path, png_output_path, diagram_specs_path, adoc_variables):
    print(f"\nRunning command as subprocess:\n{command}")
    try:
        # Using shell=True because the command string contains quoted arguments
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("\nSubprocess Output (stdout):")
        print(result.stdout)
        if result.stderr:
            print("\nSubprocess Output (stderr):")
            print(result.stderr)

        # Define source and destination paths
        source_dir = os.getcwd() # diagram_specs_path
        puml_source_path = os.path.join(source_dir, f"{base_diagram_name}.puml")
        svg_source_path = os.path.join(source_dir, f"{base_diagram_name}.svg")
        png_source_path = os.path.join(source_dir, f"{base_diagram_name}.png")
        print(f"{source_dir=} {puml_source_path=}")

        current_working_directory = os.getcwd()
        print(f"{current_working_directory=} {current_working_directory + os.path.abspath(puml_output_path)}")
        puml_dest_dir = os.path.join(current_working_directory + os.path.abspath(puml_output_path) , adoc_variables.get('puml_location', ''))
        svg_dest_dir = os.path.join(current_working_directory + os.path.abspath(adoc_variables.get("imagesdir", "")) , adoc_variables.get('svg_location', ''))
        png_dest_dir = os.path.join(current_working_directory + os.path.abspath(adoc_variables.get("imagesdir", "")) , adoc_variables.get('generate_into', ''))

        print(f"{source_dir=}\n{puml_source_path=} {puml_output_path=} {puml_dest_dir=}")

        # Create destination directories if they don't exist
        os.makedirs(puml_dest_dir, exist_ok=True)
        os.makedirs(svg_dest_dir, exist_ok=True)
        os.makedirs(png_dest_dir, exist_ok=True)

        # Move files
        if os.path.exists(puml_source_path):
            if os.path.exists(puml_dest_dir + base_diagram_name + ".puml"):
                os.remove(puml_dest_dir + base_diagram_name + ".puml")
            shutil.move(puml_source_path, puml_dest_dir)
            print(f"Moved {base_diagram_name}.puml to {puml_dest_dir}")
        if os.path.exists(svg_source_path):
            if os.path.exists(svg_dest_dir + base_diagram_name + ".svg"):
                os.remove(svg_dest_dir + base_diagram_name + ".svg")
            shutil.move(svg_source_path, svg_dest_dir)
            print(f"Moved {base_diagram_name}.svg to {svg_dest_dir}")
        if os.path.exists(png_source_path):
            if os.path.exists(png_dest_dir + base_diagram_name + ".png"):
                os.remove(png_dest_dir + base_diagram_name + ".png")
            shutil.move(png_source_path, png_dest_dir)
            print(f"Moved {base_diagram_name}.png to {png_dest_dir}")
    except subprocess.CalledProcessError as e:
        print(f"\nSubprocess failed with exit code {e.returncode}")
        print(f"Stdout: {e.stdout}")
        print(f"Stderr: {e.stderr}")
    except FileNotFoundError:
        print("\nError: Command not found. Make sure the executable is in your PATH.")
    except Exception as e:
        print(f"\nAn unexpected error occurred while running the subprocess: {e}")

if __name__ == "__main__":
    main()
