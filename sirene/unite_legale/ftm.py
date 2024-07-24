import json
import os
import pandas as pd
from followthemoney import model
from common import config


def replace_nd(value):
    if value == "[ND]":
        return ""
    return value


def create_ftm_entities(data_frame, id_prefix="", process_nd=True):
    schema = model.get("Company")
    entities = []

    if process_nd is True:
        data_frame = data_frame.applymap(replace_nd)

    if schema is not None:
        for index, row in data_frame.iterrows():
            entity = model.make_entity(schema)

            entity.id = f"entity-company-{id_prefix}{index}"
            name = ""

            # Combine first names and last name
            if row.get("prenom1UniteLegale", "") != "":
                first_names = [
                    row.get("prenom1UniteLegale", ""),
                    row.get("prenom2UniteLegale", ""),
                    row.get("prenom3UniteLegale", ""),
                    row.get("prenom4UniteLegale", ""),
                ]
                name = " ".join([fname for fname in first_names if fname.strip()])
                if row.get("prenomUsuelUniteLegale", "") != "":
                    name += f" ({row.get('prenomUsuelUniteLegale', '')}) "
                name += row.get("nomUniteLegale", "")
                if row.get("nomUsageUniteLegale", "") != "":
                    name += f" ({row.get('nomUsageUniteLegale', '')})"

            # Combine company names
            if row.get("denominationUniteLegale", "") != "":
                company_names = [
                    row.get("denominationUniteLegale", ""),
                    row.get("denominationUsuelle1UniteLegale", ""),
                    row.get("denominationUsuelle2UniteLegale", ""),
                    row.get("denominationUsuelle3UniteLegale", ""),
                ]
                name += " ".join([cname for cname in company_names if cname.strip()])

            entity.add("name", name)
            entity.add("country", "France")
            entity.add("jurisdiction", "France")
            entity.add("mainCountry", "France")
            entity.add("legalForm", row.get("categorieJuridiqueUniteLegale", ""))
            entity.add("registrationNumber", row.get("siren", ""))
            entity.add("incorporationDate", row.get("dateCreationUniteLegale", ""))
            entity.add("sector", row.get("activitePrincipaleUniteLegale", ""))

            # DESCRIPTION
            description = ""
            if row.get("unitePurgeeUniteLegale", "") == "true":
                description += "Unité Purgée\n"

            if row.get("sigleUniteLegale", "") != "":
                description += (
                    f"Sigle de l'unité légale: {row.get('signeUniteLegale', '')}\n"
                )

            if row.get("sexeUniteLegale", "") != "":
                description += (
                    f"Sexe de la personne physique: {row.get('sexeUniteLegale', '')}\n"
                )

            if row.get("identifiantAssociationUniteLegale", "") != "":
                description += f"Numéro au Répertoire National des Associations ou autre répertoire d'association: {row.get('identifiantAssociationUniteLegale', '')}\n"

            if row.get("trancheEffectifsUniteLegale", "") != "":
                description += f"Tranche d’effectif salarié de l’unité légale: {row.get('trancheEffectifsUniteLegale', '')}\n"

            if row.get("anneeEffectifsUniteLegale", "") != "":
                description += f"Année de la tranche d’effectif salarié de l’unité légale: {row.get('anneeEffectifsUniteLegale', '')}\n"

            if row.get("nombrePeriodesUniteLegale", "") != "":
                description += f"Nombre de périodes dans la vie de l’unité légale: {row.get('nombrePeriodesUniteLegale', '')}\n"

            if row.get("categorieEntreprise", "") != "":
                value = row.get("categorieEntreprise", "")
                if value == "PME":
                    value = "Petite Ou Moyenne Entreprise (PME)"
                elif value == "ETI":
                    value = "Entreprise De Taille Intermédiaire (ETI)"
                elif value == "GE":
                    value = "Grande Entreprise (GE)"
                description += (
                    f"Catégorie à laquelle appartient l’entreprise: {value}\n"
                )

            if row.get("anneeCategorieEntreprise", "") != "":
                description += f"Année de validité de la catégorie d’entreprise: {row.get('anneeCategorieEntreprise', '')}\n"

            if row.get("dateDebut", "") != "":
                description += (
                    f"Date de début de la période: {row.get('dateDebut', '')}\n"
                )

            if row.get("etatAdministratifUniteLegale", "") != "":
                value = row.get("etatAdministratifUniteLegale", "")
                if value == "A":
                    value = "Entreprise Active (A)"
                if value == "C":
                    value = "Entreprise Cessée (C)"
                description += f"État de l'entreprise pendant la période: {value}\n"
                entity.add("status", value)

            if row.get("nomenclatureActivitePrincipaleUniteLegale", "") != "":
                description += f"Nomenclature de l’activité: {row.get('nomenclatureActivitePrincipaleUniteLegale', '')}\n"

            if row.get("nicSiegeUniteLegale", "") != "":
                description += f"Identifiant du siège pour la période: {row.get('nicSiegeUniteLegale', '')}\n"
                description += f"Siret du siège: {row.get('siren', '')}{row.get('nicSiegeUniteLegale', '')}\n"
            if row.get("economieSocialeSolidaireUniteLegale", "") != "":
                value = row.get("economieSocialeSolidaireUniteLegale", "")
                if value == "O":
                    value = "Oui (O)"
                elif value == "N":
                    value = "Non (N)"
                description += f"Appartenance de l’unité légale au champ de l’économie sociale et solidaire (ESS): {value}\n"

            if row.get("societeMissionUniteLegale", "") != "":
                value = row.get("societeMissionUniteLegale", "")
                if value == "O":
                    value = "Oui (O)"
                elif value == "N":
                    value = "Non (N)"

                description += f"Appartenance de l'unité au champ des sociétés à mission: {value}\n"

            if row.get("caractereemployeurunitelegale", "") != "":
                value = row.get("caractereemployeurunitelegale", "")
                if value == "O":
                    value = "Oui (O)"
                elif value == "N":
                    value = "Non (N)"
                description += f"Caractère employeur de l'entreprise: {value}\n"

            entity.add("description", description)
            entities.append(entity)
        return entities


# File paths
input_file_path = os.path.join(
    config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_PROCESSED_FILE_NAME
)
output_file_path = os.path.join(
    config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FTM_FILE_NAME
)

# Process the CSV file in chunks
chunk_size = 1000000  # 1 million, around 3.5G of RAM required

chunk_index = 0  # Track the chunk index for logging

# ==============================================================================
# DIFFUSEES
# ==============================================================================
print("Processing diffused companies...")
with open(output_file_path, "w") as f:
    for chunk in pd.read_csv(
        input_file_path, chunksize=chunk_size, dtype=config.SIRENE_UNITE_LEGALE_DTYPES
    ):
        chunk_index += 1
        print(f"Processing chunk {chunk_index}...")

        # Filter and fill NA values in the chunk
        chunk = chunk[chunk["statutDiffusionUniteLegale"] == "O"]
        chunk = chunk.fillna("")

        # Create FTM entities
        print(f"Creating FTM entities for chunk {chunk_index}...")
        ftm_entities = create_ftm_entities(chunk)
        print(f"Created {len(ftm_entities)} entities for chunk {chunk_index}.")

        # Write each entity to the JSON file, one per line
        for entity in ftm_entities:
            json.dump(entity.to_dict(), f)
            f.write("\n")  # Write each entity on a new line

    print(f"Chunk {chunk_index} written to {output_file_path}.")

print(f"Done processing all chunks. {chunk_index} chunks processed.")


# ==============================================================================
# NON DIFFUSEES
# ==============================================================================

output_file_path = os.path.join(
    config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FTM_NO_DIFFUSE_FILE_NAME
)

chunk_index = 0  # Track the chunk index for logging

print("Processing non diffused companies...")
with open(output_file_path, "w") as f:
    for chunk in pd.read_csv(
        input_file_path, chunksize=chunk_size, dtype=config.SIRENE_UNITE_LEGALE_DTYPES
    ):
        chunk_index += 1
        print(f"Processing chunk {chunk_index}...")

        # Filter and fill NA values in the chunk
        chunk = chunk[chunk["statutDiffusionUniteLegale"] == "P"]
        chunk = chunk.fillna("")

        # Create FTM entities
        print(f"Creating FTM entities for chunk {chunk_index}...")
        ftm_entities = create_ftm_entities(chunk, id_prefix="nd", process_nd=True)
        print(f"Created {len(ftm_entities)} entities for chunk {chunk_index}.")

        # Write each entity to the JSON file, one per line
        for entity in ftm_entities:
            json.dump(entity.to_dict(), f)
            f.write("\n")  # Write each entity on a new line

    print(f"Chunk {chunk_index} written to {output_file_path}.")

print(f"Done processing all chunks. {chunk_index} chunks processed.")
