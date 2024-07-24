import os
import pandas as pd
from common import config
from common import util

employee_mapping = {
    "NN": "Unité non-employeuse ou présumée non-employeuse (faute de déclaration reçue)",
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
def merge_data_frames(
    sirene_chunk, categories_df, nap_df, naf1993_df, naf1_df, naf2_df
):
    # Merging CATEGORIES JURIDIQUES
    sirene_chunk = sirene_chunk.merge(
        categories_df,
        how="left",
        left_on="categorieJuridiqueUniteLegale",
        right_on="Code",
    )
    sirene_chunk["categorieJuridiqueUniteLegale"] = sirene_chunk["Libellé"]
    sirene_chunk.drop(columns=["Code", "Libellé"], inplace=True)

    # Merging ACTIVITES NOMENCLATURES NAP
    nap_mapping = dict(zip(nap_df["NAP600"], nap_df["LIB_NAP600"]))
    nap_filter = sirene_chunk["nomenclatureActivitePrincipaleUniteLegale"] == "NAP"
    sirene_chunk.loc[nap_filter, "activitePrincipaleUniteLegale"] = sirene_chunk.loc[
        nap_filter, "activitePrincipaleUniteLegale"
    ].map(nap_mapping)

    # Merging ACTIVITES NOMENCLATURES NAF1993
    naf1993_mapping = dict(zip(naf1993_df["Code"], naf1993_df["Libellé"]))
    naf1993_filter = (
        sirene_chunk["nomenclatureActivitePrincipaleUniteLegale"] == "NAF1993"
    )
    sirene_chunk.loc[naf1993_filter, "activitePrincipaleUniteLegale"] = (
        sirene_chunk.loc[
            naf1993_filter, "activitePrincipaleUniteLegale"
        ].map(naf1993_mapping)
    )

    # Merging ACTIVITES NOMENCLATURES NAF1
    naf1_mapping = dict(zip(naf1_df["Code"], naf1_df["Libellé"]))
    naf1_filter = sirene_chunk["nomenclatureActivitePrincipaleUniteLegale"] == "NAFRev1"
    sirene_chunk.loc[naf1_filter, "activitePrincipaleUniteLegale"] = sirene_chunk.loc[
        naf1_filter, "activitePrincipaleUniteLegale"
    ].map(naf1_mapping)

    # Merging ACTIVITES NOMENCLATURES NAF2
    naf2_mapping = dict(
        zip(naf2_df["Code"], naf2_df[" Intitulés de la  NAF rév. 2, version finale "])
    )
    naf2_filter = sirene_chunk["nomenclatureActivitePrincipaleUniteLegale"] == "NAFRev2"
    sirene_chunk.loc[naf2_filter, "activitePrincipaleUniteLegale"] = sirene_chunk.loc[
        naf2_filter, "activitePrincipaleUniteLegale"
    ].map(naf2_mapping)

    # Process trancheEffectifsUniteLegale
    sirene_chunk["trancheEffectifsUniteLegale"] = sirene_chunk[
        "trancheEffectifsUniteLegale"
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

# Process SIRENE data in chunks
chunk_size = 1000000 # 1M, around 3G of RAM required
input_file_path = os.path.join(
    config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FILE_NAME
)
output_file_path = os.path.join(
    config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_PROCESSED_FILE_NAME
)

with pd.read_csv(
    input_file_path, chunksize=chunk_size, dtype=config.SIRENE_UNITE_LEGALE_DTYPES
) as reader:
    for i, sirene_chunk in enumerate(reader):
        print(f"Processing chunk {i + 1}...")
        sirene_chunk = merge_data_frames(
            sirene_chunk,
            categories_juridiques_data_frame,
            nomenclature_activites_nap_data_frame,
            nomenclature_activites_naf1993_data_frame,
            nomenclature_activites_naf1_data_frame,
            nomenclature_activites_naf2_data_frame,
        )

        # Write the processed chunk to a CSV file
        if i == 0:
            sirene_chunk.to_csv(output_file_path, index=False, mode="w")
        else:
            sirene_chunk.to_csv(output_file_path, index=False, mode="a", header=False)

print(f"Wrote {output_file_path}.")
