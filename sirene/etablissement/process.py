import os
import pandas as pd
from common import config
from common import util

employee_mapping = {
    "NN": "Etablissement non-employeur ou présumée non-employeur (faute de déclaration reçue)",
    "00": "0 salarié (n'ayant pas d'effectif au 31/12 mais ayant employé des salariés au cours de l'année de référence)",
    "01": "1 ou 2 salariés",
    "02": "3 à 5 salariés",
    "03": "6 à 9 salariés",
    "11": "10 à 19 salariés",
    "12": "20 à 49 salariés",
    "21": "50 à 99 salariés",
    "22": "100 à 199 salariés",
    "31": "200 à 249 salariés",
    "32": "250 à 499 salariés",
    "41": "500 à 999 salariés",
    "42": "1 000 à 1 999 salariés",
    "51": "2 000 à 4 999 salariés",
    "52": "5 000 à 9 999 salariés",
    "53": "10 000 salariés et plus",
    "": 'donnée manquante ou "sans objet"',
}


def map_employee_code(value):
    return employee_mapping.get(value, value)


# Helper function to merge data frames
def merge_data_frames(sirene_chunk, nap_df, naf1993_df, naf1_df, naf2_df, nafa_df):
    # Merging ACTIVITES NOMENCLATURES NAP
    nap_mapping = dict(zip(nap_df["NAP600"], nap_df["LIB_NAP600"]))
    nap_filter = sirene_chunk["nomenclatureActivitePrincipaleEtablissement"] == "NAP"
    sirene_chunk.loc[nap_filter, "activitePrincipaleEtablissement"] = sirene_chunk.loc[
        nap_filter, "activitePrincipaleEtablissement"
    ].map(nap_mapping)

    # Merging ACTIVITES NOMENCLATURES NAF1993
    naf1993_mapping = dict(zip(naf1993_df["Code"], naf1993_df["Libellé"]))
    naf1993_filter = (
        sirene_chunk["nomenclatureActivitePrincipaleEtablissement"] == "NAF1993"
    )
    sirene_chunk.loc[naf1993_filter, "activitePrincipaleEtablissement"] = (
        sirene_chunk.loc[
            naf1993_filter, "activitePrincipaleEtablissement"
        ].map(naf1993_mapping)
    )

    # Merging ACTIVITES NOMENCLATURES NAF1
    naf1_mapping = dict(zip(naf1_df["Code"], naf1_df["Libellé"]))
    naf1_filter = (
        sirene_chunk["nomenclatureActivitePrincipaleEtablissement"] == "NAFRev1"
    )
    sirene_chunk.loc[naf1_filter, "activitePrincipaleEtablissement"] = sirene_chunk.loc[
        naf1_filter, "activitePrincipaleEtablissement"
    ].map(naf1_mapping)

    # Merging ACTIVITES NOMENCLATURES NAF2
    naf2_mapping = dict(
        zip(naf2_df["Code"], naf2_df[" Intitulés de la  NAF rév. 2, version finale "])
    )
    naf2_filter = (
        sirene_chunk["nomenclatureActivitePrincipaleEtablissement"] == "NAFRev2"
    )
    sirene_chunk.loc[naf2_filter, "activitePrincipaleEtablissement"] = sirene_chunk.loc[
        naf2_filter, "activitePrincipaleEtablissement"
    ].map(naf2_mapping)

    # Merging ACTIVITES NOMENCLATURES NAFA
    # Replace '.' and '-' in the 'Nafa2' column
    nafa_df["Nafa2"] = nafa_df["Nafa2"].str.replace(".", "").str.replace("-", "")
    nafa_mapping = nafa_df.set_index("Nafa2")["description"].to_dict()
    sirene_chunk["activitePrincipaleRegistreMetiersEtablissement"] = sirene_chunk["activitePrincipaleRegistreMetiersEtablissement"].map(nafa_mapping)

    # Process trancheEffectifsUniteLegale
    sirene_chunk["trancheEffectifsEtablissement"] = sirene_chunk[
        "trancheEffectifsEtablissement"
    ].map(map_employee_code)

    return sirene_chunk


# Load static data frames
categories_juridiques_data_frame = util.parse_xls(
    os.path.join(config.DATASETS_DIRECTORY, config.CATEGORIES_JURIDIQUES_FILE_NAME),
    sheet_name=2,
    skip_rows=3,
    dtype=config.CATEGORIES_JURIDIQUES_DTYPES,
)

nomenclature_activites_nap_data_frame = util.parse_xls(
    os.path.join(
        config.DATASETS_DIRECTORY, config.NOMENCLATURE_ACTIVITES_NAP_FILE_NAME
    ),
    dtype=config.NOMENCLATURE_ACTIVITES_NAP_DTYPES,
)

nomenclature_activites_naf1993_data_frame = util.parse_xls(
    os.path.join(
        config.DATASETS_DIRECTORY, config.NOMENCLATURE_ACTIVITES_NAF1993_FILE_NAME
    ),
    skip_rows=1,
    dtype=config.NOMENCLATURE_ACTIVITES_NAF1993_DTYPES,
)

nomenclature_activites_naf1_data_frame = util.parse_xls(
    os.path.join(
        config.DATASETS_DIRECTORY, config.NOMENCLATURE_ACTIVITES_NAF1_FILE_NAME
    ),
    skip_rows=1,
    dtype=config.NOMENCLATURE_ACTIVITES_NAF1_DTYPES,
)

nomenclature_activites_naf2_data_frame = util.parse_xls(
    os.path.join(
        config.DATASETS_DIRECTORY, config.NOMENCLATURE_ACTIVITES_NAF2_FILE_NAME
    ),
    dtype=config.NOMENCLATURE_ACTIVITES_NAF2_DTYPES,
)

nomenclature_activites_nafa_data_frame = util.parse_csv(
    os.path.join(
        config.DATASETS_DIRECTORY, config.NOMENCLATURE_ACTIVITES_NAFA_FILE_NAME
    ),
    dtype=config.NOMENCLATURE_ACTIVITES_NAFA_DTYPES,
)

# Process SIRENE data in chunks
chunk_size = config.CHUNK_SIZE
input_file_path = os.path.join(
    config.DATASETS_DIRECTORY, config.SIRENE_ETABLISSEMENT_FILE_NAME
)
output_file_path = os.path.join(
    config.DATASETS_DIRECTORY, config.SIRENE_ETABLISSEMENT_PROCESSED_FILE_NAME
)

with pd.read_csv(
    input_file_path, chunksize=chunk_size, dtype=config.SIRENE_ETABLISSEMENT_DTYPES
) as reader:
    for i, sirene_chunk in enumerate(reader):
        print(f"Processing chunk {i + 1}...")
        sirene_chunk = merge_data_frames(
            sirene_chunk,
            nomenclature_activites_nap_data_frame,
            nomenclature_activites_naf1993_data_frame,
            nomenclature_activites_naf1_data_frame,
            nomenclature_activites_naf2_data_frame,
            nomenclature_activites_nafa_data_frame,
        )

        # Write the processed chunk to a CSV file
        if i == 0:
            sirene_chunk.to_csv(output_file_path, index=False, mode="w")
        else:
            sirene_chunk.to_csv(output_file_path, index=False, mode="a", header=False)

print(f"Wrote {output_file_path}.")
