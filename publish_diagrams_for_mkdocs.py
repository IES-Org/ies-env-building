#!/usr/bin/env python3
"""
Generate CBD-style diagrams for every rdfs:Class in a given namespace.

For each class in the namespace:
  - Render a diagram specification from a Jinja2 template (with {{ focus_node }} and {{ output_stem }})
  - Call ontology_diagram_from_spec.py with that spec
  - Move the generated .puml/.svg/.png files (created in project root by the tool)
    into output_dir, renaming nothing (names come from :outputTo)
"""

import argparse
import subprocess
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from rdflib import Graph, URIRef, RDF, RDFS, Namespace


def generate_diagrams_for_namespace_classes(
    namespace,
    template_path: str,
    output_dir: str,
    script_path: str,
    graph_files,
    supporting_ontology: str,
):
    # Normalise namespace string
    if isinstance(namespace, Namespace):
        ns_str = str(namespace)
    else:
        ns_str = str(namespace)

    if not ns_str.endswith(("#", "/")):
        ns_str += "#"

    # --- 1. Load ontology graphs ---
    g = Graph()
    for f in graph_files:
        g.parse(f)

    # --- 2. Find namespace-restricted classes ---
    classes_in_ns = {
        s
        for s in g.subjects(RDF.type, RDFS.Class)
        if isinstance(s, URIRef) and str(s).startswith(ns_str)
    }

    if not classes_in_ns:
        print(f"No rdfs:Class found in namespace {ns_str}")
        return

    # --- 3. Setup Jinja2 environment ---
    template_path = Path(template_path)
    env = Environment(loader=FileSystemLoader(str(template_path.parent)))
    template = env.get_template(template_path.name)

    # Output dir
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Stable ordering
    def sort_key(uri):
        try:
            return g.qname(uri)
        except Exception:
            return str(uri)

    # --- 4. Loop over each class ---
    for class_iri in sorted(classes_in_ns, key=sort_key):
        original_qname = g.qname(class_iri)         # e.g. "building:Building"
        qname_safe = original_qname.replace(":", "_")
        output_stem = f"{qname_safe}_cbd"           # matches template's :outputTo

        # --- Render diagram-spec template ---
        rendered = template.render(
            focus_node=original_qname,
            output_stem=output_stem,
        )

        spec_filename = f"{qname_safe}_cbd.ttl"
        spec_path = output_dir / spec_filename

        with spec_path.open("w", encoding="utf-8") as f:
            f.write(rendered)

        print(f"[INFO] Created diagram spec: {spec_path}")

        # --- 5. Call ontology_diagram_from_spec.py ---
        cmd = [
            "python",
            script_path,
            "--graph",
            *graph_files,
            "-supporting_ontology",
            supporting_ontology,
            "--diagram_spec",
            str(spec_path),
        ]

        print(f"[INFO] Running: {' '.join(cmd)}")
        subprocess.run(cmd, check=True)

        # --- 6. Move generated files from project root into output_dir ---
        root = Path(".")  # project root — where the utility writes outputs
        suffixes = ["puml", "svg", "png"]

        for suf in suffixes:
            src = root / f"{output_stem}.{suf}"
            dest = output_dir / f"{output_stem}.{suf}"

            if src.exists():
                shutil.move(str(src), str(dest))
                print(f"[OK] Moved {src} → {dest}")
            else:
                print(f"[WARN] Expected output missing: {src}")

        print(f"[DONE] Completed diagram for {original_qname}\n")


# ---------------------------- CLI HANDLER ----------------------------

def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate CBD diagrams for all rdfs:Class in a namespace."
    )

    parser.add_argument(
        "--namespace",
        required=True,
        help="Namespace URI of the classes to diagram.",
    )
    parser.add_argument(
        "--template",
        required=True,
        help="Path to Jinja2 diagram spec template (.ttl.j2).",
    )
    parser.add_argument(
        "--output_dir",
        required=True,
        help="Directory for diagram specs and final diagram outputs.",
    )
    parser.add_argument(
        "--script_path",
        default="/Users/simonshapiro/dbt/0_Tooling/CommandLineTools/ontology_diagram_from_spec.py",
        help="Path to ontology_diagram_from_spec.py",
    )
    parser.add_argument(
        "--graph",
        nargs="+",
        required=True,
        help="Ontology graph TTL files (same as CLI --graph).",
    )
    parser.add_argument(
        "--supporting_ontology",
        default="common/specification/ies-common.ttl",
        help="Supporting ontology TTL file.",
    )

    return parser.parse_args()


def main():
    args = parse_args()
    generate_diagrams_for_namespace_classes(
        namespace=args.namespace,
        template_path=args.template,
        output_dir=args.output_dir,
        script_path=args.script_path,
        graph_files=args.graph,
        supporting_ontology=args.supporting_ontology,
    )


if __name__ == "__main__":
    main()