import rdflib
import argparse

# SPARQL queries
powertype_rule = """
CONSTRUCT {
    ?x rdfs:subClassOf ?a .
}
WHERE {
    ?a <http://ies.data.gov.uk/ontology/ies4#powertype> ?b .
    ?x a ?bb .
    ?bb rdfs:subClassOf* ?b .
}
"""

subclass_inference_rule = """
CONSTRUCT {
    ?this rdf:type ?superClass .
}
WHERE {
    {
        SELECT ?this ?superClass WHERE {
            ?this rdf:type ?subClass .
            ?subClass rdfs:subClassOf ?superClass .
        }
    }
    FILTER NOT EXISTS {
        ?this rdf:type ?superClass .
    }
}
"""

def validate_domain_range(g):
    invalid_count = 0
    for s, p, o in g:
        # Test domains of p
        for domain in g.objects(p, rdflib.RDFS.domain):
            if domain not in g.objects(s, rdflib.RDF.type):
                print(f"Domain violation: subject {s} not in domain {domain} of property {p}")
                invalid_count += 1
                for o in g.objects(s, rdflib.RDF.type):
                    print(f"  Subject {s} has type {o}")
        # Test ranges of p
        for range in g.objects(p, rdflib.RDFS.range):
            if range not in g.objects(o, rdflib.RDF.type):
                print(f"Range violation: object {o} not in range {range} of property {p}") 
                invalid_count += 1
                for o_type in g.objects(o, rdflib.RDF.type):
                    print(f"  Object {o} has type {o_type}")
    return invalid_count

def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description='Check domain and range violations in RDF data.')
    parser.add_argument('data_files', nargs='+', help='List of RDF data files to process.')
    args = parser.parse_args()

    # 1. Load Data
    g = rdflib.Graph()
    for f in args.data_files:
        print(f"Loading data from: {f}")
        g.parse(f, format="turtle")
    print(f"Initial graph size: {len(g)} triples")

    # 2. Simulate Inference
    print("\nApplying Powertype inference rule...")
    powertype_inferred_triples = g.query(powertype_rule)
    for t in powertype_inferred_triples:
        g.add(t)
    print(f"Graph size after Powertype rule: {len(g)} triples")

    print("\nApplying Subclass inference rule iteratively...")
    while True:
        inferred_triples_result = g.query(subclass_inference_rule)
        if not inferred_triples_result:
            print("No new subclass inferences to add. Inference complete.")
            break

        graph_size_before = len(g)
        for t in inferred_triples_result:
            g.add(t)
        graph_size_after = len(g)

        if graph_size_after == graph_size_before:
            print("No new subclass inferences in this pass. Inference complete.")
            break
        else:
            print(f"Added {graph_size_after - graph_size_before} new triples. Continuing inference...")

    print(f"Final graph size after all inference: {len(g)} triples")
    g.serialize("post_inference_g.ttl", format="turtle")
    # 3. Run Validation Query
    print("\nValidating domain and range...")
    invalid_count = validate_domain_range(g)
    print(f"\nValidation complete. Found {invalid_count} domain/range violations.")

if __name__ == "__main__":
    main()
