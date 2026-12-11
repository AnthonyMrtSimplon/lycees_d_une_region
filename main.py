import matplotlib.pyplot as plt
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

infos_lycees_manquants = resultats_2025_pdl[
    [
        "uai",
        "libelle_uai",
        "secteur",
        "code_commune",
        "libelle_commune",
        "code_departement",
        "libelle_departement",
        "libelle_academie",
        "code_region",
        "libelle_region",
    ]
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
infos_val_manquante = (
    infos_lycees_manquants[infos_lycees_manquants["uai"] == val_manquante]
    .iloc[0]
    .to_dict()
)
print(
    f"Ce lycee ne se trouve pas dans le fichier d'ips. Voici ces infos : {infos_val_manquante}"
)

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

nb_lycees_par_secteur = merge.groupby("secteur").size()
tx_mention_moy = merge.groupby("secteur")["taux_men_total"].mean().round(1)
ips_moyen = merge.groupby("secteur")["ips_voie_gt"].mean().round(1)
val_ajoutée_moy = merge.groupby("secteur")["va_men_total"].mean().round(1)
nb_lycees_par_secteur.name = "nb_lycee"
tx_mention_moy.name = "tx mention moy"
ips_moyen.name = "ips moy"
val_ajoutée_moy.name = "valeur ajoutée moyenne"

tableau = (
    nb_lycees_par_secteur.to_frame()
    .join(tx_mention_moy)
    .join(ips_moyen)
    .join(val_ajoutée_moy)
)
print(f"Ci joint, des indicateurs des lycees par secteur : \n {tableau}")
tx_mention_moy_tot = merge["taux_men_total"].mean().round(1)
print(f"Le tx de mention moyen en 2025 dans le PDL est : {tx_mention_moy_tot}")

corr_ips_tx_ment = (100 * (merge["ips_voie_gt"].corr(merge["taux_men_total"]))).round(1)
print(f"L'IPS et le taux de mention au bac à une correlation de : {corr_ips_tx_ment} %")


# # 1. Nuage de points : une couleur par secteur //// correction Selim
# # Une couleur par secteur, la même dans les deux graphes
# couleurs = {"public": "tab:blue", "privé sous contrat": "tab:orange"}

# for secteur in ["public", "privé sous contrat"]:
#     groupe = lycees[lycees["secteur"] == secteur]
#     plt.scatter(groupe["ips_voie_gt"], groupe["taux_men_total"], label=secteur, color=couleurs[secteur])


public = merge[merge["secteur"] == "public"]
prive = merge[merge["secteur"] == "privé sous contrat"]


plt.scatter(
    public["taux_men_total"],
    public["ips_voie_gt"],
    c="#7613b8ff",
    alpha=0.7,
    edgecolors="white",
    label="Lycées public",
)

plt.scatter(
    prive["taux_men_total"],
    prive["ips_voie_gt"],
    c="#4badee",
    alpha=0.7,
    edgecolors="white",
    label="Lycées prive",
)

plt.xlabel("taux de mentions moyen, en %")
plt.ylabel("IPS moyen")
plt.title("Taux de mention selon l'IPS, par secteur")
plt.legend()
plt.savefig("figures/nuage-ips-mentions.png")
plt.close()


# # 2. Taux de mentions moyen par tranche d'IPS et par secteur // correction Selim
# bornes = [0, 110, 125, 140, 200]
# noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]
# lycees["tranche"] = pd.cut(lycees["ips_voie_gt"], bins=bornes, labels=noms)

## float("inf") etant l'infini // bins defini les tranches // tranche dans une colonne
merge["tranche d'IPS"] = pd.cut(
    merge["ips_voie_gt"],
    bins=[0, 110, 125, 140, float("inf")],
    labels=["moins de 110", "110 à 125", "125 à 140", "plus de 140"],
)
# Le observed = flase nous permet d'afficher un colonne même si la valeur est egale à 0.
moy_secteur = (
    merge.groupby(["tranche d'IPS", "secteur"], observed=False)["taux_men_total"]
    .mean()
    .unstack()
)

# # Nombre de lycées par tranche et par secteur
# effectifs = merge.groupby(["tranche d'IPS", "secteur"], observed=False).size().unstack()

print(
    f"Ce joint le tableau correspondant au mention moyenne par tranche d'ips {moy_secteur}"
)

couleurs = {"public": "#7613b8ff", "privé sous contrat": "#4badee"}

graph = moy_secteur.plot(kind="bar", color=[couleurs[i] for i in moy_secteur.columns])
# plt.ylabel("taux de mentions moyen, en %")
# plt.xticks(rotation=0)
# plt.title("Taux de mentions moyen par tranche d'IPS")
# plt.savefig("figures/tranches-ips.png")


############################################################
# Ajouter les effectifs dans le graphique (public)
############################################################

FONTSIZE_EFFECTIFS = 8
ECART_RECTANGLE_EFFECTIF = 2
COLOR_EFFECTIFS = "black"
DECALAGE_EFFECTIFS_PRIVES = 0.25


ips_moyens_publics = moy_secteur["public"].tolist()
effectifs_public = (
    merge.groupby(["tranche d'IPS", "secteur"], observed=False)
    .size()
    .unstack()["public"]
    .tolist()
)

compteur = 0
for ips_moyen, effectif in zip(ips_moyens_publics, effectifs_public):
    plt.annotate(
        f"n={effectif}",
        (compteur, ips_moyen + ECART_RECTANGLE_EFFECTIF),
        fontsize=FONTSIZE_EFFECTIFS,
        color=COLOR_EFFECTIFS,
    )
    compteur += 1

############################################################
# Ajouter les effectifs dans le graphique (prive)
############################################################
ips_moyens_prives = moy_secteur["privé sous contrat"].tolist()
effectifs_prives = (
    merge.groupby(["tranche d'IPS", "secteur"], observed=False)
    .size()
    .unstack()["privé sous contrat"]
    .tolist()
)

compteur = 0
for ips_moyen, effectif in zip(ips_moyens_prives, effectifs_prives):
    plt.annotate(
        f"n={effectif}",
        (compteur - DECALAGE_EFFECTIFS_PRIVES, ips_moyen + ECART_RECTANGLE_EFFECTIF),
        fontsize=FONTSIZE_EFFECTIFS,
        color=COLOR_EFFECTIFS,
    )
    compteur += 1

graph.set_ylim(0, 100)
plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen, en %")
plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xticks(rotation=0)
plt.savefig("figures/tranches-ips.png")
plt.close()
# plt.show()

print(moy_secteur.round(1).fillna("Néant").to_markdown())
