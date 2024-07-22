# ==============================================================================
# CONSTANTS
# ==============================================================================
DATASETS_DIRECTORY = "./datasets"

# ==============================================================================
# CATEGORIES JURIDIQUES DOWNLOAD
# ==============================================================================
CATEGORIES_JURIDIQUES_FILE_NAME = "categories_juridiques.xls"
CATEGORIES_JURIDIQUES_URL = (
    "https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls"
)
CATEGORIES_JURIDIQUES_DTYPES = {"Code": "string", "Libellé": "string"}

# ==============================================================================
# SIRENE UNITE LEGALE DOWNLOAD
# ==============================================================================
SIRENE_UNITE_LEGALE_ZIP_FILE_NAME = "sirene_unite_legale.zip"
SIRENE_UNITE_LEGALE_ZIP_URL = (
    "https://www.data.gouv.fr/fr/datasets/r/825f4199-cadd-486c-ac46-a65a8ea1a047"
)
SIRENE_UNITE_LEGALE_ZIP_EXTRACT_FILE_NAME = "StockUniteLegale_utf8.csv"
SIRENE_UNITE_LEGALE_FILE_NAME = "sirene_unite_legale.csv"
SIRENE_UNITE_LEGALE_DTYPES = {
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#1
    # Non-historisé. Numérique de longueur 9.
    "siren": int,
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#26
    # O : Unité diffusible
    # P : Unité en diffusion partielle
    "statutDiffusionUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#28
    # Non-historisé. Liste de codes : true ou null.
    "unitePurgeeUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#8
    # Non-historisé. Format date, de longueur 10 (AAAA-MM-JJ) ou null
    "dateCreationUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#25
    # Non-historisé. Texte de longueur 20, ou null, ou [ND] si l'unité est en diffusion partielle.
    "sigleUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#24
    # F : Féminin
    # M : Masculin
    "sexeUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#21
    # Non-historisé. Texte longueur 20, ou null, ou [ND] si l'unité est en diffusion partielle.
    "prenom1UniteLegale": "string",
    "prenom2UniteLegale": "string",
    "prenom3UniteLegale": "string",
    "prenom4UniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#22
    # Non-historisé. Texte longueur 20, ou null, ou [ND] si l'unité est en diffusion partielle.
    "prenomUsuelUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#23
    # Non-historisé. Texte longueur 100, ou null, ou [ND] si l'unité est en diffusion partielle.
    "pseudonymeUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#20
    # Non-historisé. Texte longueur 10, ou null.
    "identifiantAssociationUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#27
    # Non-historisé. Liste de codes, de longueur 2
    # NN : Unité non-employeuse ou présumée non-employeuse (faute de déclaration reçue)
    # 00 : 0 salarié (n'ayant pas d'effectif au 31/12 mais ayant employé des salariés au cours de l'année de référence)
    # 01 : 1 ou 2 salariés
    # 02 : 3 à 5 salariés
    # 03 : 6 à 9 salariés
    # 11 : 10 à 19 salariés
    # 12 : 20 à 49 salariés
    # 21 : 50 à 99 salariés
    # 22 : 100 à 199 salariés
    # 31 : 200 à 249 salariés
    # 32 : 250 à 499 salariés
    # 41 : 500 à 999 salariés
    # 42 : 1 000 à 1 999 salariés
    # 51 : 2 000 à 4 999 salariés
    # 52 : 5 000 à 9 999 salariés
    # 53 : 10 000 salariés et plus
    # null : donnée manquante ou "sans objet"
    "trancheEffectifsUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#4
    # Non-historisé. Date, de longueur 4, format AAAA, ou null.
    "anneeEffectifsUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#9
    # Non-historisé. Format date, de longueur 19 (AAAA-MM-JJTHH:MM:SS) ou null
    "dateDernierTraitementUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#17
    # Non-historisé. Longueur 2, numérique.
    "nombrePeriodesUniteLegale": int,
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#6
    # Non-historisé. Liste de codes, de longueur 3
    # PME : petite ou moyenne entreprise
    # ETI : entreprise de taille intermédiaire
    # GE : grande entreprise
    # null : donnée manquante ou "sans objet"
    "categorieEntreprise": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#3
    # Non-historisé. Date, de longueur 4, format AAAA.
    "anneeCategorieEntreprise": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#29
    # Date, de longueur 10, format AAAA-MM-JJ, ou null.
    "dateDebut": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#14
    # Historisé. Liste de codes, de longueur 1, ou null
    # A : l'entreprise est administrativement active (même mise en sommeil, c'est à dire avec tous ses établissements fermés) ;
    # C : l'entreprise est administrativement cessée.
    "etatAdministratifUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#16
    # Historisé. Texte de longueur 100, ou null, ou [ND] si l'unité est en diffusion partielle.
    "nomUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#19
    # Historisé. Texte de longueur 100, ou null, ou [ND] si l'unité est en diffusion partielle.
    "nomUsageUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#11
    # Historisé. Format texte, de longueur 120, ou null, ou [ND] si l'unité est en diffusion partielle.
    "denominationUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#12
    # Historisé. Format texte, de longueur 70, ou null, ou [ND] si l'unité est en diffusion partielle.
    "denominationUsuelle1UniteLegale": "string",
    "denominationUsuelle2UniteLegale": "string",
    "denominationUsuelle3UniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#7
    # Historisé. Liste de codes, de longueur 4
    "categorieJuridiqueUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#2
    # Historisé. Liste de codes, de longueur 6.
    "activitePrincipaleUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#18
    # Historisé. Liste de codes, longueur 8, ou null.
    # NAFRev2
    # NAFRev1
    # NAF1993
    # NAP
    "nomenclatureActivitePrincipaleUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#15
    # Historisé. Texte de longueur 5 (numérique), ou null
    "nicSiegeUniteLegale": int,
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#13
    # Historisé. Liste de codes, de longueur 1, ou null.
    # O : l'entreprise appartient au champ de l'économie sociale et solidaire ;
    # N : l'entreprise n'appartient pas au champ de l'économie sociale et solidaire.
    "economieSocialeSolidaireUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#131
    # Historisé. Liste de codes, de longueur 1, ou null.
    # O : l'entreprise appartient au champ des sociétés à mission ;
    # N : l'entreprise n'appartient pas au champ des sociétés à mission.
    "societeMissionUniteLegale": "category",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#5
    # Historisé. Liste de codes, de longueur 1
    # O : unité légale employeuse
    # N : unité légale non employeuse
    # null : donnée manquante ou "sans objet"
    "caractereEmployeurUniteLegale": "category",
}
