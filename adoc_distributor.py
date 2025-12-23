import argparse
import re
from pathlib import Path
import shutil

def extract_asciidoc_variables(filepath):
    variables = {}
    variable_pattern = re.compile(r'^:([^:]+):\s*(.*)$')
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            match = variable_pattern.match(line.strip())
            if match:
                key, value = match.groups()
                variables[key.strip()] = value.strip()
    return variables

def find_local_images_and_links(filepath):
    image_pattern = re.compile(r'image::([^\[]+)')
    link_pattern = re.compile(r'link:([^\[]+)')
    local_refs = []

    with open(filepath, 'r', encoding='utf-8') as f:
        for lineno, line in enumerate(f, 1):
            for match in image_pattern.finditer(line):
                ref = match.group(1).strip()
                if not (ref.startswith('http://') or ref.startswith('https://')):
                    local_refs.append(('image', ref, lineno))
            for match in link_pattern.finditer(line):
                ref = match.group(1).strip()
                if not (ref.startswith('http://') or ref.startswith('https://')):
                    local_refs.append(('link', ref, lineno))
    return local_refs

def echo_with_resolved_paths(filepath, variables={}, args=None):
    imagesdir = variables.get('imagesdir', '')
    image_pattern = re.compile(r'image::([^\[]+)')
    link_pattern = re.compile(r'link:([^\[]+)')
    include_pattern = re.compile(r'include::([^\[]+)')
    base_dir = Path(filepath).parent
    chapter_dir = Path(variables['built_directory'])
    chapter_name = Path(variables['built_filename'] + ".adoc")
    dest_path = Path.cwd() / chapter_dir
    print(f"Destination path: {dest_path}")
    dest_path.mkdir(parents=True, exist_ok=True)

    def resolve_local_path(ref_type, ref, base_dir, imagesdir):
        ref_path = Path(ref)
        if ref_type == 'image' and imagesdir:
            return (base_dir / imagesdir / ref_path).resolve()
        else:
            return (base_dir / ref_path).resolve()

    with open(filepath, 'r', encoding='utf-8') as f:
        # use chapter_name for the echo write
        with open(dest_path / chapter_name, 'w', encoding='utf-8') as out_f:
            for line in f:
                new_line = line
                resolved = Path()
                for match in image_pattern.finditer(line):
                    ref = match.group(1).strip()
                    if not (ref.startswith('http://') or ref.startswith('https://')):
                        resolved = resolve_local_path('image', ref, base_dir, imagesdir)
                        new_line = new_line.replace(f'image::{ref}', f'image::{resolved.name}')
                for match in link_pattern.finditer(line):
                    ref = match.group(1).strip()
                    if not (ref.startswith('http://') or ref.startswith('https://') or ref.startswith('/')):
                        resolved = (base_dir / Path(ref)).resolve()
                        new_line = new_line.replace(f'link:{ref}', f'link:{resolved.name}')
                for match in include_pattern.finditer(line):
                    ref = match.group(1).strip()
                    # AsciiDoc treats includes as relative to the current file unless absolute (starts with '/')
                    if not (ref.startswith('http://') or ref.startswith('https://') or ref.startswith('/')):
                        resolved = (base_dir / Path(ref)).resolve()
                        new_line = new_line.replace(f'include::{ref}', f'include::{resolved.name}')
                    ref = match.group(1).strip()
                if resolved.is_file():
                    shutil.copy(resolved, dest_path)
                # Only write lines that are not AsciiDoc variable definitions
                if not re.match(r'^:([^:]+):\s*(.*)$', new_line.strip()):
                    out_f.write(new_line)

def main():

    parser = argparse.ArgumentParser(description="adoc_distributor script")
    # Add arguments here as needed, e.g.:
    parser.add_argument('filepath', help='Path to the AsciiDoc file')
    parser.add_argument('--dest-dir', type=str, default='.', help='Destination directory for output files')
    args = parser.parse_args()
    # Main logic goes here
    variables = extract_asciidoc_variables(args.filepath)
    print("Extracted AsciiDoc variables:")
    for key, value in variables.items():
        print(f"{key}: {value}")

    print("\nEchoing file with resolved local image and link paths:\n")
    echo_with_resolved_paths(args.filepath, variables, args)

if __name__ == "__main__":
    main()