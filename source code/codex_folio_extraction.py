import pandas as pd


def generate_data(
    base_url,
    configurations,
    codex_id,
    codex_type="https://w3id.org/irnerio/ontology/memo/Codex",
):
    folio_data = []
    side_data = []
    text_data = []
    codex_data = []

    for config in configurations:
        start_range = config["start_range"]
        end_range = config["end_range"]
        liber_iob = config["liber_iob"]
        include_last_verso = config.get("include_last_verso", True)
        start_side = config.get("start_side", "r")

        text_id = f"{liber_iob}/text"
        text_type = "https://w3id.org/irnerio/ontology/memo/Text"

        for i in range(start_range, end_range + 1):
            sides = ["r"]

            if i == start_range and start_side == "v":
                sides = ["v"]

            if i != start_range and i != end_range:
                sides.append("v")

            if i == end_range:
                if include_last_verso and not (
                    i == start_range and start_side == "v"
                ):
                    sides.append("v")

            for side in sides:
                page_id = f"{liber_iob}#page{i}{side}"
                part_file = f"{page_id}.jpg"

                side_type = (
                    "https://w3id.org/irnerio/ontology/memo/Recto"
                    if side == "r"
                    else "https://w3id.org/irnerio/ontology/memo/Verso"
                )

                folio_data.append(
                    {
                        "id": page_id,
                        "http://www.w3.org/1999/02/22-rdf-syntax-ns#type":
                            "https://w3id.org/irnerio/ontology/memo/Folio",
                        "http://purl.org/vocab/frbr/core#part": part_file,
                    }
                )

                side_data.append(
                    {
                        "id": part_file,
                        "http://www.w3.org/1999/02/22-rdf-syntax-ns#type": side_type,
                        "http://purl.org/dc/terms/identifier":
                            f"{base_url}{i:03d}{side}",
                    }
                )

                text_data.append(
                    {
                        "id": text_id,
                        "http://www.w3.org/1999/02/22-rdf-syntax-ns#type": text_type,
                        "http://purl.org/vocab/frbr/core#part": page_id,
                    }
                )

                codex_data.append(
                    {
                        "id": codex_id,
                        "http://www.w3.org/1999/02/22-rdf-syntax-ns#type": codex_type,
                        "http://purl.org/vocab/frbr/core#part": page_id,
                    }
                )

    return folio_data, side_data, text_data, codex_data


configurations = [
    {
        "start_range": 82,
        "end_range": 82,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/quaestiones-ex-variis-interpretibus/quaestio-de-solutione-pensionis-propter-bellum",
        "include_last_verso": False,
        "start_side": "r",
    },
    {
        "start_range": 82,
        "end_range": 82,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/quaestiones-ex-variis-interpretibus/quaestio-de-successione-et-donationibus",
        "include_last_verso": False,
        "start_side": "r",
    },
    {
        "start_range": 82,
        "end_range": 83,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/quaestiones-ex-variis-interpretibus/quaestio-de-successione-fratris-et-sororis",
        "include_last_verso": False,
        "start_side": "r",
    },
    {
        "start_range": 83,
        "end_range": 84,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/quaestiones-ex-variis-interpretibus/quaestio-de-consilio-sapientis-et-de-successione-sine-filiis",
        "include_last_verso": False,
        "start_side": "r",
    },
    {
        "start_range": 84,
        "end_range": 85,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/quaestiones-ex-variis-interpretibus/quaestio-de-obligationibus-minorum",
        "include_last_verso": False,
        "start_side": "r",
    },
    {
        "start_range": 85,
        "end_range": 85,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/quaestiones-ex-variis-interpretibus/quaestio-de-successione",
        "include_last_verso": True,
        "start_side": "r",
    },
    {
        "start_range": 86,
        "end_range": 86,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/quaestiones-ex-variis-interpretibus/quaestio-de-litis-contestatione",
        "include_last_verso": False,
        "start_side": "r",
    },
    {
        "start_range": 86,
        "end_range": 86,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/quaestiones-ex-variis-interpretibus/quaestio-de-testamento-in-favorem-fratris",
        "include_last_verso": True,
        "start_side": "v",
    },
    {
        "start_range": 210,
        "end_range": 210,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/de-roboratione-pacti-iuramento/In-l-sancimus",
        "include_last_verso": False,
        "start_side": "r",
    },
    {
        "start_range": 234,
        "end_range": 234,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/de-roboratione-pacti-iuramento/In-l-sacrosancte",
        "include_last_verso": True,
        "start_side": "v",
    },
    {
        "start_range": 247,
        "end_range": 258,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/lecturae-super-quibusdam-capitulis-decretalium/con-particolare-riferimento-in-ordine-confuso",
        "include_last_verso": True,
        "start_side": "r",
    },
    {
        "start_range": 274,
        "end_range": 275,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/lecturae-super-quibusdam-capitulis-decretalium/in-c-sicut",
        "include_last_verso": False,
        "start_side": "r",
    },
    {
        "start_range": 259,
        "end_range": 273,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/lectura-super-duobus-cap-decretalium/lectura-super",
        "include_last_verso": True,
        "start_side": "r",
    },
    {
        "start_range": 275,
        "end_range": 277,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/lectura-super-duobus-cap-decretalium/lectura-super-c-ad-nostram-de-emptione-et-venditione",
        "include_last_verso": True,
        "start_side": "v",
    },
    {
        "start_range": 278,
        "end_range": 279,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/tractatus-de-turbata-possessione/lectura-super-c-consilium",
        "include_last_verso": True,
        "start_side": "r",
    },
    {
        "start_range": 279,
        "end_range": 280,
        "liber_iob": "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/documentCollection/codex-081/!main/tractatus-de-turbata-possessione/lectura-super-c-ex-literis",
        "include_last_verso": False,
        "start_side": "v",
    },
]


folio_data, side_data, text_data, codex_data = generate_data(
    base_url="http://irnerio.cirsfid.unibo.it/browser/081/",
    configurations=configurations,
    codex_id=(
        "https://w3id.org/irnerio-mosaico/ontology/mmdio/akn/it/"
        "documentCollection/codex-081/!main.html"
    ),
)

folio_df = pd.DataFrame(folio_data)
side_df = pd.DataFrame(side_data)
text_df = pd.DataFrame(text_data)
codex_df = pd.DataFrame(codex_data)

output_file = "codex_081_folios.xlsx"

with pd.ExcelWriter(output_file) as writer:
    folio_df.to_excel(writer, sheet_name="folio", index=False)
    side_df.to_excel(writer, sheet_name="side", index=False)
    text_df.to_excel(writer, sheet_name="text", index=False)
    codex_df.to_excel(writer, sheet_name="codex", index=False)