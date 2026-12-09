import pandas as pd

resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";"
)
lycees = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";")

resultats_2025 = resultats[resultats["annee"] == 2025]
ips_lycees_2025 = lycees = lycees[lycees["rentree_scolaire"] == "2024-2025"]
# print(resultats_2025["libelle_region"].unique().tolist())
# print(ips_lycees_2025["region_academique"].unique().tolist())
ips_lycees_2025_pdl = ips_lycees_2025[
    ips_lycees_2025["region_academique"] == "PAYS DE LA LOIRE"
]
resultats_2025_pdl = resultats_2025[
    resultats_2025["libelle_region"] == "PAYS DE LA LOIRE"
]
# print(ips_lycees_2025_pdl)
# print(resultats_2025_pdl)

nb_ligne_tab_lycees = len(ips_lycees_2025_pdl)
val_uai_unique_lycees = ips_lycees_2025_pdl["uai"].nunique()
diff_nb_ligne_nb_uai_lycees = nb_ligne_tab_lycees - val_uai_unique_lycees

nb_ligne_tab_resultats = len(resultats_2025_pdl)
val_uai_unique_tab_resultat = resultats_2025_pdl["uai"].nunique()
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


ips_lycees_2025_pdl_reduit = ips_lycees_2025_pdl[["uai", "ips_voie_gt"]]
resultats_2025_reduit = resultats_2025_pdl[
    ["uai", "secteur", "taux_men_total", "va_men_total"]
]

uai_in_resultats_notin_lycees = resultats_2025_reduit[
    ~resultats_2025_reduit["uai"].isin(ips_lycees_2025_pdl_reduit["uai"])
]
uai_in_lycee_notin_resultats = ips_lycees_2025_pdl_reduit[
    ~ips_lycees_2025_pdl_reduit["uai"].isin(resultats_2025_reduit["uai"])
]

val_manquante = uai_in_resultats_notin_lycees["uai"].to_string(index=False)
infos_val_manquante = resultats_2025_pdl[resultats_2025_pdl["uai"] == val_manquante]
print(infos_val_manquante)

merge = pd.merge(resultats_2025_reduit, ips_lycees_2025_pdl_reduit, on="uai")
# val_manquante_merge_secteur = merge["secteur"].isna().sum()
# val_manquante_merge_tx_ment_tot = merge["taux_men_total"].isna().sum()
# val_manquante_merge_va_ment_tot = merge["va_men_total"].isna().sum()
# val_manquante_merge_ips_voie_gt = merge["ips_voie_gt"].isna().sum()
# print(val_manquante_merge_secteur)
# print(val_manquante_merge_tx_ment_tot)
# print(val_manquante_merge_va_ment_tot)
# print(val_manquante_merge_ips_voie_gt)


def valeur_manquante(table):
    valeurs_manquantes = {}
    for colonne in table:
        valeurs_manquantes[colonne] = int(table[colonne].isna().sum())
    return valeurs_manquantes


print(
    f"Voici le nombre de valeurs manquantes par colonne de la table merge : {valeur_manquante(merge)}"
)
