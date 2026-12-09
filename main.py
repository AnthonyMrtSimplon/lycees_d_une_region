import pandas as pd

resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";"
)
lycees = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";")

resultats_2025 = resultats[resultats["annee"] == 2025]
ips_lycees_2025 = lycees = lycees[lycees["rentree_scolaire"] == "2024-2025"]
# print(ips_lycees_2025["region_academique"].unique().tolist())
ips_lycees_2025_pdl = ips_lycees_2025[
    ips_lycees_2025["region_academique"] == "PAYS DE LA LOIRE"
]
print(ips_lycees_2025_pdl)
print(resultats_2025)

nb_ligne_tab_lycees = len(ips_lycees_2025_pdl)
val_uai_unique_lycees = ips_lycees_2025_pdl["uai"].nunique()
diff_nb_ligne_nb_uai_lycees = nb_ligne_tab_lycees - val_uai_unique_lycees

nb_ligne_tab_resultats = len(resultats_2025)
val_uai_unique_tab_resultat = resultats_2025["uai"].nunique()
diff_nb_ligne_nb_uai_resultat = nb_ligne_tab_resultats - val_uai_unique_tab_resultat

# print(ips_lycees_2025_pdl.columns.tolist())
# print(
#     f"La table lycee filtrée sur la rentrée 2024-2025 et PDL contient : {nb_ligne_tab_lycees} lignes"
# )
# print(
#     f"La colonne uai de la table lycee filtrée sur la rentrée 2024-2025 et PDL contient : {val_uai_unique_lycees} lignes"
# )
print(
    f"On a bien {diff_nb_ligne_nb_uai_lycees} ligne uai en double dans la table lycee filtrée sur la rentrée 2024-2025 et PDL"
)

print(
    f"On a bien {diff_nb_ligne_nb_uai_resultat} ligne uai en double dans la table resultat filtrée sur l'année 2025"
)
print("On peut passer au merge sur uai")

# merge = pd.merge(resultats_2025,ips_lycees_2025_pdl)
