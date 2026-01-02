

import rdflib

# Define file paths
data_files = [
    "/Users/simonshapiro/ies-building/common/src/ontology/ontology.ttl",
    "/Users/simonshapiro/ies-building/src/ontology/ies-building1.ttl",
    "/Users/simonshapiro/ies-building/src/data/data.ttl"
]

# SPARQL queries extracted from the conformance.ttl shapes file

powertype_rule = """
CONSTRUCT {
    ?x rdfs:subClassOf ?a .
}
WHERE {
    ?a <http://informationexchangestandard.org/ont/ies/common/powertype> ?b .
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

validation_query = """
SELECT ?s ?p ?o ?domain ?range WHERE {
    ?s ?p ?o .

    OPTIONAL { ?p rdfs:domain ?domain . }
    OPTIONAL { ?p rdfs:range ?range . }

    FILTER (
      (BOUND(?domain) && NOT EXISTS {
        ?s a ?stype .
        ?stype rdfs:subClassOf* ?domain .
      })
      ||
      (isIRI(?o) && BOUND(?range) && NOT EXISTS {
        ?o a ?otype .
        ?otype rdfs:subClassOf* ?range .
      })
    )
}
"""

# 1. Load Data
g = rdflib.Graph()
for f in data_files:
    print(f"Loading data from: {f}")
    g.parse(f, format="turtle")
print(f"Initial graph size: {len(g)} triples")

# 2. Simulate Inference
# Apply Powertype rule
print("\nApplying Powertype inference rule...")
powertype_inferred_triples = g.query(powertype_rule)
for t in powertype_inferred_triples:
    g.add(t)
print(f"Graph size after Powertype rule: {len(g)} triples")


# Apply Subclass inference rule iteratively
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

# Debugging: Check if ex:BST_194635b2 is inferred as ies:BoundingState
check_query = """
ASK {
    ex:BST_194635b2 a ies:BoundingState .
}
"""
result = g.query(check_query)
for row in result:
    print(f"Is ex:BST_194635b2 an ies:BoundingState after inference? {row}")


# 3. Run Validation Query
print("\nRunning validation query to find violations...")
results = g.query(validation_query)

# 4. Report Violations
print(f"Found {len(results)} validation violations:")
print("-" * 20)
if not results:
    print("No violations found.")
else:
    for row in results:
        print(f"Violation:")
        print(f"  - Subject:   {row.s}")
        print(f"  - Predicate: {row.p}")
        print(f"  - Object:    {row.o}")
        if row.domain:
            print(f"  - Expected Subject Type (Domain): {row.domain}")
        if row.range:
            print(f"  - Expected Object Type (Range):  {row.range}")
        print("-" * 20)

