import argparse
import json
from pathlib import Path 
from rdflib import Graph, RDF, RDFS, OWL, URIRef, BNode, Literal, Namespace
from jinja2 import Template 

def node_to_qname_or_str(g: Graph, node):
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

def nest_data(combo: Graph, data_list, pretty=False):
    """
    Takes a list of dicts containing
    subclass, meta, and instance keys and 
    returns nested dict-of-dicts structure.
    """

    result = {}

    for entry in data_list:
        subclass = node_to_qname_or_str(combo, entry["subclass"]) if pretty else entry["subclass"]
        meta = node_to_qname_or_str(combo, entry["meta"]) if pretty else entry["meta"]
        instance = node_to_qname_or_str(combo, entry["instance"]) if pretty else entry["instance"]

        # ensure subclass exists
        if subclass not in result:
            result[subclass] = {}

        # ensure meta exists inside subclass
        if meta not in result[subclass]:
            result[subclass][meta] = []

        # append instance
        result[subclass][meta].append(instance)

    return result


def main():

    IES = Namespace("http://informationexchangestandard.org/ont/ies/common/")
    BUILD = Namespace("http://informationexchangestandard.org/ont/ies-building#")
    OLD_BUILD = Namespace("http://ies.data.gov.uk/ontology/ies-building1#")
    IES_EXT = Namespace("http://informationexchangestandard.org/ont/ies-extension#")

    supporting_ontology_files = args.supporting_ontology_files
    domain_ontology_files = args.domain_ontology_files
    output_file = args.output_file

    supporting_ontology = Graph()
    for s_file in supporting_ontology_files:
        supporting_ontology.parse(s_file, format="turtle")

    new_g = Graph()
    for d_file in domain_ontology_files:
        new_g.parse(d_file, format="turtle")

    combo = supporting_ontology + new_g

    collector = []
    details = {}
    for s in combo.transitive_subjects(RDFS.subClassOf, IES.ClassOfElement):
        for i in new_g.subjects(RDF.type, s):
            subclass = new_g.value(i, RDFS.subClassOf)
            collector.append({
                "subclass": subclass,
                "meta": s,
                "instance": i
            })  
            print(node_to_qname_or_str(combo, s), node_to_qname_or_str(combo, i), node_to_qname_or_str(combo, subclass))

    collector_dict = nest_data(combo, collector)
    details = {}
    for s in collector_dict.keys():
        details[node_to_qname_or_str(combo, s)] = {
            "label": combo.value(s, RDFS.label),
            "comment": combo.value(s, RDFS.comment)
        }
        for m in collector_dict[s].keys():
            details[node_to_qname_or_str(combo, m)] = {
                "label": combo.value(m, RDFS.label),
                "comment": combo.value(m, RDFS.comment)
            }
    print(f"Collected {len(collector)} classification instances.")
    collector_dict = nest_data(combo, collector)
    print(json.dumps(collector_dict, indent=2))
    details = {}
    for s in collector_dict.keys():
        details[node_to_qname_or_str(combo, s)] = {
            "label": combo.value(s, RDFS.label),
            "comment": combo.value(s, RDFS.comment)
        }
        for m in collector_dict[s].keys():
            details[node_to_qname_or_str(combo, m)] = {
                "label": combo.value(m, RDFS.label),
                "comment": combo.value(m, RDFS.comment)
            }

    with open("publish_classification_instances_template.jinja", "r", encoding="utf-8") as f:
        template_str = f.read()     

    template = Template(template_str)
    markdown_output = template.render(classifications=nest_data(combo, collector, pretty=True), details=details)
    # print(markdown_output)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(markdown_output)

if __name__ == "__main__":
    # set up argument parser
    parser = argparse.ArgumentParser(description="Publish classification instances from a Turtle file.")
    parser.add_argument("--supporting-ontology-files", nargs="+", required=True, help="List of Turtle files to process.")
    parser.add_argument("--domain-ontology-files", nargs="+", required=True, help="List of Turtle files to process.")
    parser.add_argument("--output-file", required=True, help="Output Markdown file path.")
    args = parser.parse_args()
    main()
