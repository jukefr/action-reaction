# ==============================================================================
# CONSTANTS
# ==============================================================================
DATASETS_DIRECTORY = "./datasets"
CHUNK_SIZE = 1000000 # 1M, around 2-3G of RAM required

# ==============================================================================
# CATEGORIES JURIDIQUES DOWNLOAD
# ==============================================================================
CATEGORIES_JURIDIQUES_FILE_NAME = "categories_juridiques.xls"
CATEGORIES_JURIDIQUES_URL = (
    "https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls"
)
CATEGORIES_JURIDIQUES_DTYPES = {"Code": "string", "Libellé": "string"}

# ==============================================================================
# NOMENCLATURES D'ACTIVITES
# ==============================================================================
# 1973-1993
NOMENCLATURE_ACTIVITES_NAP_FILE_NAME = "nomenclature_activites_nap.xls"
NOMENCLATURE_ACTIVITES_NAP_URL = (
    "https://www.insee.fr/fr/statistiques/fichier/3582824/NAP%201973_1993.xls"
)
NOMENCLATURE_ACTIVITES_NAP_DTYPES = {
    "NAP15": "string",
    "NAP40": "string",
    "NAP100": "string",
    "NAP600": "string",
    "LIB_NAP600": "string",
    "LIB_NAP100": "string",
    "LIB_NAP40": "string",
    "LIB_NAP15": "string",
}

# 1993 - 2003
NOMENCLATURE_ACTIVITES_NAF1993_FILE_NAME = "nomenclature_activites_naf1993.xls"
NOMENCLATURE_ACTIVITES_NAF1993_URL = (
    "https://www.insee.fr/fr/statistiques/fichier/2408178/naf1993_liste_n5.xls"
)
NOMENCLATURE_ACTIVITES_NAF1993_DTYPES = {"Code": "string", "Libellé": "string"}

# 2003 - 2008
NOMENCLATURE_ACTIVITES_NAF1_FILE_NAME = "nomenclature_activites_naf1.xls"
NOMENCLATURE_ACTIVITES_NAF1_URL = (
    "https://www.insee.fr/fr/statistiques/fichier/2408180/naf2003_liste_n5.xls"
)
NOMENCLATURE_ACTIVITES_NAF1_DTYPES = {"Code": "string", "Libellé": "string"}

# 2008 -
NOMENCLATURE_ACTIVITES_NAF2_FILE_NAME = "nomenclature_activites_naf2.xls"
NOMENCLATURE_ACTIVITES_NAF2_URL = (
    "https://www.insee.fr/fr/statistiques/fichier/2120875/int_courts_naf_rev_2.xls"
)
NOMENCLATURE_ACTIVITES_NAF2_DTYPES = {
    "ligne": "string",
    "Code": "string",
    " Intitulés de la  NAF rév. 2, version finale ": "string",
    "Intitulés NAF rév. 2, \nen 65 caractères": "string",
    "Intitulés NAF rév. 2, \nen 40 caractères": "string",
}

# NAFA
NOMENCLATURE_ACTIVITES_NAFA_FILE_NAME = "nomenclature_activites_nafa.csv"
NOMENCLATURE_ACTIVITES_NAFA_URL = (
    "https://www.data.gouv.fr/fr/datasets/r/2d40c001-a102-4abb-99b3-21f0357ad0fa"
)
NOMENCLATURE_ACTIVITES_NAFA_DTYPES = {
    "Nafa2": "string",
    "description": "string",
    "Nafa1": "string",
    "Libellé nafa1": "string",
}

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
    "siren": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#26
    # O : Unité diffusible
    # P : Unité en diffusion partielle
    "statutDiffusionUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#28
    # Non-historisé. Liste de codes : true ou null.
    "unitePurgeeUniteLegale": "string",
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
    "sexeUniteLegale": "string",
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
    "trancheEffectifsUniteLegale": "string",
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
    "nombrePeriodesUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#6
    # Non-historisé. Liste de codes, de longueur 3
    # PME : petite ou moyenne entreprise
    # ETI : entreprise de taille intermédiaire
    # GE : grande entreprise
    # null : donnée manquante ou "sans objet"
    "categorieEntreprise": "string",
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
    "etatAdministratifUniteLegale": "string",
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
    "categorieJuridiqueUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#2
    # Historisé. Liste de codes, de longueur 6.
    "activitePrincipaleUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#18
    # Historisé. Liste de codes, longueur 8, ou null.
    # NAFRev2
    # NAFRev1
    # NAF1993
    # NAP
    "nomenclatureActivitePrincipaleUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#15
    # Historisé. Texte de longueur 5 (numérique), ou null
    "nicSiegeUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#13
    # Historisé. Liste de codes, de longueur 1, ou null.
    # O : l'entreprise appartient au champ de l'économie sociale et solidaire ;
    # N : l'entreprise n'appartient pas au champ de l'économie sociale et solidaire.
    "economieSocialeSolidaireUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#131
    # Historisé. Liste de codes, de longueur 1, ou null.
    # O : l'entreprise appartient au champ des sociétés à mission ;
    # N : l'entreprise n'appartient pas au champ des sociétés à mission.
    "societeMissionUniteLegale": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#5
    # Historisé. Liste de codes, de longueur 1
    # O : unité légale employeuse
    # N : unité légale non employeuse
    # null : donnée manquante ou "sans objet"
    "caractereEmployeurUniteLegale": "string",
}

SIRENE_UNITE_LEGALE_PROCESSED_FILE_NAME = "sirene_unite_legale_processed.csv"
SIRENE_UNITE_LEGALE_FTM_FILE_NAME = "sirene_unite_legale.ftm.json"
SIRENE_UNITE_LEGALE_FTM_NO_DIFFUSE_FILE_NAME = "sirene_unite_legale_no_diffuse.ftm.json"


# ==============================================================================
# SIRENE ETABLISSEMENT DOWNLOAD
# ==============================================================================
SIRENE_ETABLISSEMENT_ZIP_FILE_NAME = "sirene_etablissement.zip"
SIRENE_ETABLISSEMENT_ZIP_URL = (
    "https://www.data.gouv.fr/fr/datasets/r/0651fb76-bcf3-4f6a-a38d-bc04fa708576"
)
SIRENE_ETABLISSEMENT_ZIP_EXTRACT_FILE_NAME = "StockEtablissement_utf8.csv"
SIRENE_ETABLISSEMENT_FILE_NAME = "sirene_etablissement.csv"
SIRENE_ETABLISSEMENT_DTYPES = {
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#1
    # Non-historisé. Numérique de longueur 9.
    "siren": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#67
    # Non-historisé. Texte de longueur 5.
    "nic": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#32
    # Non-historisé. Texte numérique de longueur 14.
    "siret": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#72
    # Non-historisé. Liste de codes de longueur 1 :
    # O : Établissement diffusible
    # P : Établissement en diffusion partielle
    "statutDiffusionEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#47
    # Non-historisé. Date, longueur 10, format AAAA-MM-JJ, ou null.
    "dateCreationEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#73
    # Non-historisé. Liste de codes, de longueur 2
    # Format :
    # NN : Etablissement non-employeur ou présumé non-employeur (faute de déclaration reçue) - Voir exemple ci-dessous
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
    "trancheEffectifsEtablissement": "string",
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#24
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#35
    # Non-historisé. Date, de longueur 4, format AAAA, ou null.
    "anneeEffectifsEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#34
    # Non-historisé. Liste de codes, de longueur 6, 4 chiffres et 1 lettre (sans point) correspondant au code APET, suivis d'une lettre spécifique à la NAFA
    "activitePrincipaleRegistreMetiersEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#48
    # Non-historisé. Date, longueur 19, format AAAA-MM-JJTHH:MM:SS, ou null.
    "dateDernierTraitementEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#53
    # Non-historisé. Texte de longueur 5, format true ou false.
    "etablissementSiege": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#68
    # Non-historisé. Numérique de longueur 2.
    "nombrePeriodesEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#45
    # Non-historisé. Texte de longueur 38, ou null, ou [ND] si l'unité est en diffusion partielle.
    "complementAdresseEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#70
    # Non-historisé. Texte de longueur 4, ou null, ou [ND] si l'unité est en diffusion partielle.
    "numeroVoieEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#55
    # Non-historisé. Longueur 4. Texte, ou null, ou [ND] si l'unité est en diffusion partielle.
    "indiceRepetitionEtablissement": "string",
    # =====================================================================
    "dernierNumeroVoieEtablissement": "string",
    # =====================================================================
    "indiceRepetitionDernierNumeroVoieEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#74
    # Non-historisé. Liste de codes, de longueur 4, ou null, ou [ND] si l'unité est en diffusion partielle.
    # Liste des types de voie normalisés :
    # AIRE : Aire
    # ALL : Allée
    # AV : Avenue
    # BASE : Base
    # BD : Boulevard
    # CAMI : Cami
    # CAR : Carrefour
    # CHE : Chemin
    # CHEM : Cheminement
    # CHS : Chaussée
    # CITE : Cité
    # CLOS : Clos
    # COIN : Coin
    # COR : Corniche
    # COTE : Cote
    # COUR : Cour
    # CRS : Cours
    # DOM : Domaine
    # DSC : Descente
    # ECA : Ecart
    # ESP : Esplanade
    # FG : Faubourg
    # GARE : Gare
    # GR : Grande Rue
    # HAM : Hameau
    # HLE : Halle
    # ILOT : Ilôt
    # IMP : Impasse
    # LD : Lieu dit
    # LOT : Lotissement
    # MAR : Marché
    # MTE : Montée
    # PARC : Parc
    # PAS : Passage
    # PL : Place
    # PLAN : Plan
    # PLN : Plaine
    # PLT : Plateau
    # PONT : Pont
    # PORT : Port
    # PRO : Promenade
    # PRV : Parvis
    # QUA : Quartier
    # QUAI : Quai
    # RES : Résidence
    # RLE : Ruelle
    # ROC : Rocade
    # RPT : Rond Point
    # RTE : Route
    # RUE : Rue
    # SEN : Sente - Sentier
    # SQ : Square
    # TOUR : Tour
    # TPL : Terre-plein
    # TRA : Traverse
    # VLA : Villa
    # VLGE : Village
    # VOIE : Voie
    # ZA : Zone artisanale
    # ZAC : Zone d'aménagement concerté
    # ZAD : Zone d'aménagement différé
    # ZI : Zone industrielle
    # ZONE : Zone
    "typeVoieEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#65
    # Non-historisé. Texte de longueur 100, ou null, ou [ND] si l'unité est en diffusion partielle.
    "libelleVoieEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#43
    # Non-historisé. Texte de longueur 5, ou null, ou [ND] si l'unité est en diffusion partielle.
    "codePostalEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#59
    # Non-historisé. Texte de longueur 100, ou null.
    "libelleCommuneEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#61
    # Non-historisé. Texte de longueur 100, ou null.
    "libelleCommuneEtrangerEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#50
    # Non-historisé. Texte de longueur 26, ou null, ou [ND] si l'unité est en diffusion partielle.
    # Exemples :
    # BP : Boîte postale
    # TSA : Tri par service à l'arrivée
    # LP : Local postal
    # RP : Référence postale
    # SP : Secteur postal
    # CP : Case postale
    # CE : Case entreprise
    # CS : Course spéciale
    # POSTE RESTANTE
    # CIDEX : Courrier individuel à distribution exceptionnelle
    # CASE, NIVEAU : Mots utilisés pour la distribution interne du courrier à LA DEFENSE
    # CASIER : Utilisé pour le centre commercial des Quatre Temps
    # SILIC, SENIA, MAREE, FLEURS� : Utilisés sur le site de Rungis
    "distributionSpecialeEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#39
    # Non-historisé. Liste de codes de longueur 5, ou null.
    "codeCommuneEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#37
    # Non-historisé. Texte de longueur 9, même si les codes cedex sont sur 5 positions numériques, ou null, ou [ND] si l'unité est en diffusion partielle.
    "codeCedexEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#57
    # Non-historisé. Texte de longueur 100, ou null, ou [ND] si l'unité est en diffusion partielle.
    "libelleCedexEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#41
    # Non-historisé. Liste de codes, longueur 5, ou null.
    "codePaysEtrangerEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#63
    # Non-historisé. Texte de longueur 100, ou null.
    "libellePaysEtrangerEtablissement": "string",
    # =====================================================================
    "identifiantAdresseEtablissement": "string",
    # =====================================================================
    "coordonneeLambertAbscisseEtablissement": "string",
    # =====================================================================
    "coordonneeLambertOrdonneeEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#46
    # Non-historisé. Texte de longueur 38, ou null, ou [ND] si l'unité est en diffusion partielle.
    "complementAdresse2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#71
    # Non-historisé. Texte de longueur 4, ou null, ou [ND] si l'unité est en diffusion partielle.
    "numeroVoie2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#56
    # Non-historisé. Longueur 4. Texte, ou null, ou [ND] si l'unité est en diffusion partielle.
    "indiceRepetition2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#75
    # Non-historisé. Liste de codes, de longueur 4, ou null, ou [ND] si l'unité est en diffusion partielle.
    # Liste des types de voie normalisés :
    # AIRE : Aire
    # ALL : Allée
    # AV : Avenue
    # BASE : Base
    # BD : Boulevard
    # CAMI : Cami
    # CAR : Carrefour
    # CHE : Chemin
    # CHEM : Cheminement
    # CHS : Chaussée
    # CITE : Cité
    # CLOS : Clos
    # COIN : Coin
    # COR : Corniche
    # COTE : Cote
    # COUR : Cour
    # CRS : Cours
    # DOM : Domaine
    # DSC : Descente
    # ECA : Ecart
    # ESP : Esplanade
    # FG : Faubourg
    # GARE : Gare
    # GR : Grande Rue
    # HAM : Hameau
    # HLE : Halle
    # ILOT : Ilôt
    # IMP : Impasse
    # LD : Lieu dit
    # LOT : Lotissement
    # MAR : Marché
    # MTE : Montée
    # PARC : Parc
    # PAS : Passage
    # PL : Place
    # PLAN : Plan
    # PLN : Plaine
    # PLT : Plateau
    # PONT : Pont
    # PORT : Port
    # PRO : Promenade
    # PRV : Parvis
    # QUA : Quartier
    # QUAI : Quai
    # RES : Résidence
    # RLE : Ruelle
    # ROC : Rocade
    # RPT : Rond Point
    # RTE : Route
    # RUE : Rue
    # SEN : Sente - Sentier
    # SQ : Square
    # TOUR : Tour
    # TPL : Terre-plein
    # TRA : Traverse
    # VLA : Villa
    # VLGE : Village
    # VOIE : Voie
    # ZA : Zone artisanale
    # ZAC : Zone d'aménagement concerté
    # ZAD : Zone d'aménagement différé
    # ZI : Zone industrielle
    # ZONE : Zone
    "typeVoie2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#66
    # Non-historisé. Texte de longueur 100, ou null, ou [ND] si l'unité est en diffusion partielle.
    "libelleVoie2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#44
    # Non-historisé. Texte de longueur 5, ou null, ou [ND] si l'unité est en diffusion partielle.
    "codePostal2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#60
    # Non-historisé. Texte de longueur 100, ou null.
    "libelleCommune2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#62
    # Non-historisé. Texte de longueur 100, ou null.
    "libelleCommuneEtranger2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#51
    # Non-historisé. Texte de longueur 26, ou null, ou [ND] si l'unité est en diffusion partielle.
    # Exemples :
    # BP : Boîte postale
    # TSA : Tri par service à l'arrivée
    # LP : Local postal
    # RP : Référence postale
    # SP : Secteur postal
    # CP : Case postale
    # CE : Case entreprise
    # CS : Course spéciale
    # POSTE RESTANTE
    # CIDEX : Courrier individuel à distribution exceptionnelle
    # CASE, NIVEAU : Mots utilisés pour la distribution interne du courrier à LA DEFENSE
    # CASIER : Utilisé pour le centre commercial des Quatre Temps
    # SILIC, SENIA, MAREE, FLEURS� : Utilisés sur le site de Rungis
    "distributionSpeciale2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#40
    # Non-historisé. Liste de codes de longueur 5, ou null.
    "codeCommune2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#38
    # Non-historisé. Texte de longueur 9, même si les codes cedex sont sur 5 positions numériques, ou null, ou [ND] si l'unité est en diffusion partielle.
    "codeCedex2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#58
    # Non-historisé. Texte de longueur 100, ou null, ou [ND] si l'unité est en diffusion partielle.
    "libelleCedex2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#42
    # Non-historisé. Liste de codes, longueur 5, ou null.
    "codePaysEtranger2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#64
    # Non-historisé. Texte de longueur 100, ou null.
    "libellePaysEtranger2Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#29
    # Date, de longueur 10, format AAAA-MM-JJ, ou null.
    "dateDebut": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#54
    # Historisé. Liste de codes, de longueur 1, format :
    # A : Actif
    # F : Fermé
    "etatAdministratifEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#52
    # Historisé. Texte de longueur 50 pour chaque enseigne, ou null, ou [ND] si l'unité est en diffusion partielle.
    "enseigne1Etablissement": "string",
    "enseigne2Etablissement": "string",
    "enseigne3Etablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#49
    # Historisé. Texte de longueur 100, ou null, ou [ND] si l'unité est en diffusion partielle.
    "denominationUsuelleEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#33
    # Historisé. Liste de codes
    # La variable nomenclatureActivitePrincipaleEtablissement indique à quelle nomenclature d'activité appartient le code.
    "activitePrincipaleEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#69
    # Historisé. Liste de codes, longueur 8, ou null.
    # NAFRev2
    # NAFRev1
    # NAF1993
    # NAP
    "nomenclatureActivitePrincipaleEtablissement": "string",
    # =====================================================================
    # https://sirene.fr/static-resources/htm/v_sommaire.htm#36
    # Historisé. Liste de codes, de longueur 1
    # Format :
    # O : établissement employeur
    # N : établissement non employeur
    # null : donnée manquante ou "sans objet"
    "caractereEmployeurEtablissement": "string",
}

SIRENE_ETABLISSEMENT_PROCESSED_FILE_NAME = "sirene_etablissement_processed.csv"
SIRENE_ETABLISSEMENT_FTM_FILE_NAME = "sirene_etablissement.ftm.json"
SIRENE_ETABLISSEMENT_FTM_NO_DIFFUSE_FILE_NAME = (
    "sirene_etablissement_no_diffuse.ftm.json"
)
