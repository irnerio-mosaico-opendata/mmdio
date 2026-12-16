# Medieval Manuscript Data Integration Ontology (MMDIO)

This repository contains all the resources related to the Medieval Manuscript Data Integration Ontology (MMDIO), developed using the MeLOn methodology.

## Repository Structure

- **data/current/**: Contains the current MMDIO ontology, integrated RDF datasets, and Excel source files.
- **data/previous-version/**: Contains previous versions of the MMDIO ontology and associated data resources.
- **diagrams/**: Contains the graphical representations of the MMDIO ontology created using Graffoo.
- **docs/current/**: Contains the current HTML ontology documentation published using LODE.
- **docs/previous-version/**: Contains previous versions of the ontology documentation.
- **source code/**: Contains Python scripts for metadata extraction, folio processing, data preparation, and RDF transformation.
- **sparql/**: Contains SPARQL queries and competency questions for each use case, as well as general queries for knowledge graph exploration and validation.

## Description

### Data Folder

The `data` folder includes:
- **mmdio_schema.owl**: The schema for the Medieval Manuscript Data Integration Ontology.
- **rdf_database.rdf**: The RDF database containing the extracted data according to the MMDIO schema.

### Diagrams Folder

The `diagrams` folder includes:
- **ontology_diagram.png**: The visual representation of the MMDIO, created using Graffoo.

### Docs Folder

The `docs` folder includes:
- **lode_published.html**: The HTML file published with LODE, documenting the ontology.

### SPARQL Folder

The `sparql` folder includes:
- **competency_questions_use_cases.sparql**: SPARQL queries addressing competency questions for each use case.
- **general_questions.sparql**: SPARQL queries addressing general questions.

## Usage

## Usage

1. **Ontology Modeling and Visualization**:
   - The ontology was modeled using Protégé version 5.6.9 and visualized using Graffoo version 3.25.1.

2. **Data Integration and Validation**:
   - Data were extracted according to the MMDIO schema, converted into RDF triples, and loaded and tested using GraphDB version 11.4.0.

3. **Publication**:
   - The ontology was documented and published with LODE.

## Enhancements

This process has enhanced data integration for the Mosaico and Irnerio platforms by providing a structured and comprehensive ontology for medieval manuscript data.

## Contact

For any questions or issues, please contact [faria.ferooz2@unibo.it](mailto:faria.ferooz2@unibo.it).
