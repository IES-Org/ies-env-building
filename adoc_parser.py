
import argparse
import re
import subprocess

import os
import shutil
import pathlib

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
    parser.add_argument("--line_number", type=int, default=None, help="Line number to extract content from.")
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
    except FileNotFoundError:
        print(f"\nError: File not found at {args.filepath}")
    except Exception as e:
        print(f"\nAn error occurred while reading the line: {e}")

    if args.line_number == None:
        print("Cycle through all diagrams")
        for line in filter(lambda x: re.match(r'^diagram_spec::', x), lines):
            print(f"{line.strip()=}")
            generate_and_run_command(adoc_variables, line.strip(), args)
    else:
        if 0 < args.line_number <= len(lines):
            line_content = lines[args.line_number - 1].strip()
            print(f"\nContent of line {args.line_number}:")
            print(line_content)
        else:
            print(f"\nError: Line number {args.line_number} is out of range.")
        if adoc_variables and line_content:
            new_locations = generate_and_run_command(adoc_variables, line_content, args)
            image_line = f"image::{new_locations['png_relative']}[{new_locations['diagram_label']}]"
            print(image_line)
            lines.insert(args.line_number + 1, image_line + "\n\n")
            with open(args.filepath, "w") as f:
                f.writelines(lines)
    
def get_base_diagram_data_from_specification(diagram_spec_path):
    spec = rdflib.Graph()
    spec.parse(diagram_spec_path, format="turtle")
    SPEC = rdflib.Namespace("http://ies.data.gov.uk/diagram-specification/")
    specification = spec.value(predicate=rdflib.RDF.type, object=SPEC.DiagramSpecification)
    if specification == None:
        return {}
    else:
        diagram_base = spec.value(subject=specification, predicate=SPEC.outputTo)
        diagram_label = spec.value(subject=specification, predicate=rdflib.RDFS.label)
    return {
        "diagram_base": diagram_base,
        "diagram_label": diagram_label
    }

def generate_and_run_command(adoc_variables, line_content, args):
    # Expected line content format: diagram_spec::{diagram_specs}/filename.ttl
    diagram_specs_path = pathlib.Path(adoc_variables.get('diagram_specs', ''))
    if not diagram_specs_path:
        print("\nError: 'diagram_specs' variable not found in AsciiDoc file.")
        return

    # Replace the {diagram_specs} placeholder with its actual value
    diagram_spec = line_content.replace("diagram_spec::{diagram_specs}/", "")
    print(diagram_specs_path, diagram_spec)
    full_diagram_spec_path = diagram_specs_path / diagram_spec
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
    base_diagram_data = get_base_diagram_data_from_specification(full_diagram_spec_path)
    base_diagram_name = base_diagram_data.get("diagram_base", "")
    run_command_as_subprocess(command)
    new_locations = move_output(base_diagram_name, adoc_variables, args)
    print(new_locations)
    return {**new_locations, **base_diagram_data}

def move_output(base_diagram_name, adoc_variables, args):
    source_dir = pathlib.Path(os.getcwd()) # diagram_specs_path
    adoc_parent = pathlib.Path(args.filepath).parent
    images_relative_to_adoc = pathlib.Path(adoc_variables.get("imagesdir", ""))
    puml_output_path = (adoc_parent / images_relative_to_adoc / pathlib.Path(adoc_variables.get('puml_location', ''))).resolve()
    svg_output_path = (adoc_parent / images_relative_to_adoc / pathlib.Path(adoc_variables.get('svg_location', ''))).resolve()
    png_output_path = (adoc_parent / images_relative_to_adoc / pathlib.Path(adoc_variables.get('generate_into', ''))).resolve() # Assuming generate_into is for PNG
    print(f"{puml_output_path=} {svg_output_path=} {png_output_path=}")

    # Define source and destination paths
    puml_source_path = source_dir / pathlib.Path(f"{base_diagram_name}.puml")
    svg_source_path = source_dir / pathlib.Path(f"{base_diagram_name}.svg")
    png_source_path = source_dir / pathlib.Path(f"{base_diagram_name}.png")
    print(f"{source_dir=} {puml_source_path=}")

    print(f"{source_dir=}\n{puml_source_path=} {puml_output_path=}")

    # Create destination directories if they don't exist
    os.makedirs(puml_output_path, exist_ok=True)
    os.makedirs(svg_output_path, exist_ok=True)
    os.makedirs(png_output_path, exist_ok=True)

    # Move files
    if os.path.exists(puml_source_path):
        puml_file = puml_output_path / pathlib.Path(base_diagram_name + ".puml")
        if os.path.exists(puml_file):
            os.remove(puml_file)
        shutil.move(puml_source_path, puml_output_path)
        print(f"Moved {base_diagram_name}.puml to {puml_output_path}")

    if os.path.exists(svg_source_path):
        svg_file = svg_output_path / pathlib.Path(base_diagram_name + ".svg")
        if os.path.exists(svg_file):
            os.remove(svg_file)
        shutil.move(svg_source_path, svg_output_path)
        print(f"Moved {base_diagram_name}.svg to {svg_output_path}")

    if os.path.exists(png_source_path):
        png_file = png_output_path / pathlib.Path(base_diagram_name + ".png")
        if os.path.exists(png_file):
            os.remove(png_file)
        shutil.move(png_source_path, png_output_path)
        print(f"Moved {base_diagram_name}.png to {png_output_path}")
    return {
        "puml": puml_file,
        "svg": svg_file,
        "png": png_file,
        "png_relative": pathlib.Path(adoc_variables.get('generate_into', '')) / pathlib.Path(base_diagram_name + ".png")
    }

def run_command_as_subprocess(command):
    print(f"\nRunning command as subprocess:\n{command}")
    try:
        # Using shell=True because the command string contains quoted arguments
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("\nSubprocess Output (stdout):")
        print(result.stdout)
        if result.stderr:
            print("\nSubprocess Output (stderr):")
            print(result.stderr)
    except subprocess.CalledProcessError as e:
        print(f"\nSubprocess failed with exit code {e.returncode}")
        print(f"Stdout: {e.stdout}")
        print(f"Stderr: {e.stderr}")
        raise e
    except FileNotFoundError:
        print("\nError: Command not found. Make sure the executable is in your PATH.")
        raise FileNotFoundError
    except Exception as e:
        print(f"\nAn unexpected error occurred while running the subprocess: {e}")
        raise e

if __name__ == "__main__":
    main()
