"""Build the model map, guide/map/index.html, from the ontology.

The page is template.html with the classes, properties and concept schemes of
ontology/evrepo-core.ttl written into it. Run this after changing the
ontology; tests/test_guide_map.py fails while the page is out of date.

    python guide/map/build.py
"""

import json
from pathlib import Path

import rdflib
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS, SKOS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ONTOLOGY = ROOT / "ontology" / "evrepo-core.ttl"
TEMPLATE = HERE / "template.html"
PAGE = HERE / "index.html"
NS = "https://vocab.evidence-repository.org/"
ALLOW_MULTIPLE = rdflib.URIRef(NS + "allowMultiple")


def short(term: rdflib.term.Node) -> str:
    text = str(term)
    if text.startswith(NS):
        return text[len(NS):]
    if "XMLSchema" in text:
        return "xsd:" + text.split("#")[-1]
    return text.split("#")[-1].split("/")[-1]


def data(graph: rdflib.Graph) -> dict:
    def classes_of(node: rdflib.term.Node) -> list[str]:
        if isinstance(node, rdflib.BNode):
            union = graph.value(node, OWL.unionOf)
            return [short(x) for x in Collection(graph, union)] if union else []
        return [short(node)]

    def ours(term: rdflib.term.Node) -> bool:
        return not isinstance(term, rdflib.BNode) and str(term).startswith(NS)

    classes = {}
    for cls in sorted(filter(ours, graph.subjects(RDF.type, OWL.Class))):
        classes[short(cls)] = {
            "label": str(graph.value(cls, RDFS.label) or short(cls)),
            "comment": str(graph.value(cls, RDFS.comment) or ""),
            "sub": sorted(short(o) for o in graph.objects(cls, RDFS.subClassOf) if ours(o)),
        }

    props, seen = [], set()
    for rdf_type, kind in ((OWL.ObjectProperty, "object"), (OWL.DatatypeProperty, "data"), (RDF.Property, "rdf")):
        for prop in sorted(filter(ours, graph.subjects(RDF.type, rdf_type))):
            if short(prop) in seen:
                continue
            seen.add(short(prop))
            props.append({
                "id": short(prop),
                "kind": kind,
                "label": str(graph.value(prop, RDFS.label) or short(prop)),
                "comment": str(graph.value(prop, RDFS.comment) or ""),
                "domain": sorted(x for o in graph.objects(prop, RDFS.domain) for x in classes_of(o)),
                "range": sorted(x for o in graph.objects(prop, RDFS.range) for x in classes_of(o)),
                "sup": sorted(short(o) for o in graph.objects(prop, RDFS.subPropertyOf)),
                "multi": (prop, ALLOW_MULTIPLE, rdflib.Literal(True)) in graph,
            })

    schemes = {
        short(scheme): sorted(str(graph.value(c, SKOS.prefLabel)) for c in graph.subjects(SKOS.inScheme, scheme))
        for scheme in sorted(graph.subjects(RDF.type, SKOS.ConceptScheme))
    }

    return {
        "version": str(next(graph.objects(None, OWL.versionInfo))),
        "classes": classes,
        "props": props,
        "schemes": schemes,
    }


def build() -> str:
    graph = rdflib.Graph().parse(ONTOLOGY)
    template = TEMPLATE.read_text()
    assert template.count("/*DATA*/") == 1, "template.html needs one /*DATA*/ placeholder"
    return template.replace("/*DATA*/", json.dumps(data(graph), ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    PAGE.write_text(build())
    print(f"wrote {PAGE.relative_to(ROOT)}")
