import pandas as pd
from rdflib import Graph, URIRef, Literal, Namespace
from rdflib.namespace import RDF, DCTERMS

mmdio = Namespace("https://w3id.org/irnerio-mosaico/ontology/mmdio/")
ti = Namespace("http://www.ontologydesignpatterns.org/cp/owl/timeinterval.owl#")
core = Namespace("https://w3id.org/arco/ontology/core/")
foaf = Namespace("http://xmlns.com/foaf/0.1/")
memo = Namespace("https://w3id.org/irnerio/ontology/memo/")
biro = Namespace("http://purl.org/spar/biro/")
frbr = Namespace("http://purl.org/vocab/frbr/core#")
dcterms = Namespace("http://purl.org/dc/terms/")
tvc = Namespace("http://purl.org/spar/tvc/")
fabio = Namespace("http://purl.org/spar/fabio/")
rdfs = Namespace("http://www.w3.org/2000/01/rdf-schema#")
arco = Namespace("https://w3id.org/arco/ontology/location/")
deo = Namespace("http://purl.org/spar/deo/")
rdf = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
c4o = Namespace("http://purl.org/spar/c4o/")
cito = Namespace("http://purl.org/spar/cito/")
doco = Namespace("http://purl.org/spar/doco/")

g = Graph()

g.bind("mmdio", mmdio)
g.bind("ti", ti)
g.bind("core", core)
g.bind("foaf", foaf)
g.bind("memo", memo)
g.bind("biro", biro)
g.bind("frbr", frbr)
g.bind("dcterms", dcterms)
g.bind("tvc", tvc)
g.bind("fabio", fabio)
g.bind("rdfs", rdfs)
g.bind("arco", arco)
g.bind("deo", deo)
g.bind("rdf", rdf)
g.bind("c4o", c4o)
g.bind("cito", cito)
g.bind("doco", doco)

file_path = 'Combined_until280_Folio.xlsx'
all_sheets = pd.read_excel(file_path, sheet_name=None)

def add_triples_from_df(df, graph):
    column_renames = {
        'https://w3id.org/irnerio/ontology/memo/hasTextualMetadata.1': 'https://w3id.org/irnerio/ontology/memo/hasTextualMetadata',
        'https://w3id.org/irnerio/ontology/memo/hasTextualMetadata.2': 'https://w3id.org/irnerio/ontology/memo/hasTextualMetadata',
        'https://w3id.org/irnerio/ontology/memo/hasTextualMetadata.3': 'https://w3id.org/irnerio/ontology/memo/hasTextualMetadata',
        'https://w3id.org/arco/ontology/core/hasLocation.1': 'https://w3id.org/arco/ontology/core/hasLocation',
        'http://purl.org/vocab/frbr/core#part.1': 'http://purl.org/vocab/frbr/core#part'
    }
    df = df.rename(columns=column_renames)

    for _, row in df.iterrows():
        subject = URIRef(row['id'])
        for column, value in row.items():
            if pd.notna(value) and column != 'id':
                predicate_uri = URIRef(column)
                if column == 'http://purl.org/dc/terms/identifier':
                    graph.add((subject, predicate_uri, Literal(value)))
                elif column == 'https://w3id.org/irnerio-mosaico/ontology/mmdio/hasSignature':
                    graph.add((subject, predicate_uri, Literal(value)))
                elif column == 'https://w3id.org/irnerio/ontology/memo/withTextualRole' and isinstance(value, str):
                    graph.add((subject, predicate_uri, URIRef(value)))
                elif column == 'https://w3id.org/irnerio/ontology/memo/hasSizeMeasurementUnit' and isinstance(value, str):
                    graph.add((subject, predicate_uri, URIRef(value)))
                elif column == 'https://w3id.org/arco/ontology/location/hasLocationType' and isinstance(value, str):
                    graph.add((subject, predicate_uri, URIRef(value)))
                elif isinstance(value, str) and value.startswith('https://'):
                    graph.add((subject, predicate_uri, URIRef(value)))
                else:
                    graph.add((subject, predicate_uri, Literal(value)))

for sheet_name, df in all_sheets.items():
    add_triples_from_df(df, g)

rdf_xml_file_all_sheets_path = 'irnerio-recursive-all1.rdf'
g.serialize(destination=rdf_xml_file_all_sheets_path, format='pretty-xml')