#!/usr/bin/env python3
import argparse
import os
import re
from pathlib import Path

from rdflib import Graph, RDF, RDFS, OWL, URIRef, BNode, Literal, Namespace

INFER = Namespace("http://local.inference/")

excludes = {
    RDFS.comment,
    RDFS.label,
    INFER.superClassOf
}

def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate Markdown CBD docs for rdfs:Class and owl:ObjectProperty from a TTL ontology."
    )
    parser.add_argument(
        "ttl_file",
        help="Path to the Turtle (.ttl) ontology file (e.g. ies-building.ttl)",
    )
    parser.add_argument(
        "-o",
        "--output-dir",
        help="Directory to write markdown files into (default: ./md-out)",
        default="md-out",
    )
    return parser.parse_args()


def safe_filename(name: str) -> str:
    """
    Turn a QName or URI into a safe filename.
    """
    # Replace anything not alphanumeric, dash or dot with underscore
    name = re.sub(r"[^A-Za-z0-9.\-]+", "_", name)
    return name.strip("_") or "resource"


def node_to_qname_or_str(g: Graph, node):
    """
    Render a node using prefixes wherever possible.
    """
    if isinstance(node, URIRef):
        try:
            return g.qname(node)
        except Exception:
            return str(node)
    elif isinstance(node, BNode):
        return f"_:{node}"
    elif isinstance(node, Literal):
        text = f'"{node}"'
        if node.language:
            text += f"@{node.language}"
        if node.datatype:
            try:
                dt_qname = g.qname(node.datatype)
            except Exception:
                dt_qname = str(node.datatype)
            text += f"^^{dt_qname}"
        return text
    else:
        return str(node)


def collect_prefix_lines(g: Graph):
    """
    Get prefix declarations as lines like:
    @prefix ex: <http://example.com/> .
    """
    lines = []
    for prefix, ns in g.namespaces():
        # Skip default namespace if any
        if prefix is None:
            continue
        lines.append(f"@prefix {prefix}: <{ns}> .")
    # Sort for determinism
    return sorted(lines)


def main():
    args = parse_args()

    ttl_path = Path(args.ttl_file)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    g = Graph()
    g.parse(ttl_path, format="turtle")
    # perform local super class inference
    for s, o in g.subject_objects(RDFS.subClassOf):
        g.add((o, INFER.superClassOf, s))

    # Collect rdfs:Class and owl:ObjectProperty
    classes = set(g.subjects(RDF.type, RDFS.Class))
    obj_props = set(g.subjects(RDF.type, OWL.ObjectProperty))

    # Sort alphabetically by qname/URI string
    def sort_key(node):
        if isinstance(node, URIRef):
            try:
                return g.qname(node)
            except Exception:
                return str(node)
        return str(node)

    sorted_classes = sorted(classes, key=sort_key)
    sorted_props = sorted(obj_props, key=sort_key)

# make index page
    index_lines = []
    index_lines.append("# Ontology Index")
    index_lines.append("")
    index_lines.append("## Classes")
    index_lines.append("")
    for node in sorted_classes:
        title = node_to_qname_or_str(g, node)
        filename = safe_filename(title) + ".md"
        index_lines.append(f"- [{title}](./{filename})")
    index_lines.append("")
    index_lines.append("## Object Properties")
    index_lines.append("")
    for node in sorted_props:
        title = node_to_qname_or_str(g, node)
        filename = safe_filename(title) + ".md"
        index_lines.append(f"- [{title}](./{filename})")
    index_lines.append("")
    index_path = out_dir / "INDEX.md"
    index_path.write_text("\n".join(index_lines), encoding="utf-8")
    print(f"Wrote {index_path}")

    prefix_lines = collect_prefix_lines(g)

    for node in list(sorted_classes) + list(sorted_props):
        # Compute label for heading and filename
        title = node_to_qname_or_str(g, node)
        filename = safe_filename(title) + ".md"
        filepath = out_dir / filename

        # Get CBD for this node
        cbd_graph = g.cbd(node)

        # Group CBD triples by predicate
        by_pred = {}
        for s, p, o in cbd_graph:
            by_pred.setdefault(p, []).append((s, o))

        # Build markdown content
        lines = []

        # Title
        lines.append(f"# {title}")
        lines.append("")

        # Prefix section at top
        # if prefix_lines:
        #     lines.append("```turtle")
        #     lines.extend(prefix_lines)
        #     lines.append("```")
        #     lines.append("")

        # Optional quick summary: any rdfs:label / rdfs:comment directly on the node
        labels = list(g.objects(node, RDFS.label))
        comments = list(g.objects(node, RDFS.comment))
        super_classes = list(g.objects(node, INFER.superClassOf))
        if labels or comments or super_classes:
            if labels:
                lines.append("**Label(s):** " + ", ".join(str(l) for l in labels))
            if comments:
                lines.append("")
                lines.append("**Comment(s):**")
                for c in comments:
                    lines.append(f"- {c}")
            if super_classes:
                lines.append("")
                lines.append("**Super Class Of:**")
                for s in super_classes:
                    lines.append("")
                    lines.append(f"- [{node_to_qname_or_str(g, s)}](../{safe_filename(node_to_qname_or_str(g, s))}/)")
            lines.append("")

        # Properties as subheadings
        # Sort predicates by qname/name
        for pred in filter(lambda x:x not in excludes, sorted(by_pred.keys(), key=lambda p: node_to_qname_or_str(g, p))):
            pred_name = node_to_qname_or_str(g, pred)
            lines.append(f"## {pred_name}")
            lines.append("")

            triples = by_pred[pred]
            # Group by subject for clarity
            # But in most CBDs, subject will often be just `node` or related bnodes.
            for s, o in sorted(triples, key=lambda t: (node_to_qname_or_str(g, t[0]), node_to_qname_or_str(g, t[1]))):
                s_str = node_to_qname_or_str(g, s)
                o_str = node_to_qname_or_str(g, o)
                if pred == RDFS.subClassOf:
                    if o in g.subjects(RDF.type, None):
                        o_str = f"[{o_str}](./{safe_filename(node_to_qname_or_str(g, o))}.md)"
                # If the subject is the main node, we can omit it from display to keep it cleaner.
                if s == node:
                    lines.append(f"- {o_str}")
                else:
                    lines.append(f"- **{s_str}** → {o_str}")
            lines.append("")
        lines.append(f"![Generated Diagram](cbd_diagrams/{safe_filename(title)}_cbd.png)")
        lines.append("")
        lines.append(f"[Return to Index](INDEX.md)")

        # Write markdown file
        filepath.write_text("\n".join(lines), encoding="utf-8")
        print(f"Wrote {filepath}")


if __name__ == "__main__":
    main()