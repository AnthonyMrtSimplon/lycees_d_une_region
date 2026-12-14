# Projet brief_6_bis
'''powershell
On choisit une région (Pays de la loire) et on regarde si les lycées privés font mieux que les lycées publics.
Mieux en terme de resultats des lycées en prenant en compte les ips
'''

## Mes données
'''
Deux fichiers : fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv et fr-en-ips-lycees-ap2023.csv
Ce qu'elles représentent : l'indice social et les resultats ades eleves.
La source : (DEPP, data.education.gouv.fr)
La licence :(Licence Ouverte 2.0)

Il faut les copier dans le dossier data
'''

## Installer
'''
Dans VS Code > File > Open Folder > brief_6_bis
Puis toujours dans VS Code, aller dans : View > Terminal 
copier coller dedans ce qui suit :
'''
'''pyhton
uv venv
uv pip install -r requirements.txt
'''

## Lancer
'''pyhton
uv run python main.py
'''

## Resultats
### Contrôles de qualité des données
'''
- **Table lycées** (filtrée sur la rentrée 2024-2025 et la région Pays de la Loire) : 0 UAI en double.
- **Table résultats** (filtrée sur l'année 2025) : 0 UAI en double.
- On peut faire la jointure (`merge`) sur la colonne `uai`.
'''

### Lycée absent du fichier IPS

| Champ | Valeur |
|---|---|
| UAI | 0720896H |
| Établissement | Lycée Prytanée National Militaire |
| Secteur | Public |
| Commune | La Flèche (72154) |
| Département | Sarthe (72) |
| Académie | Nantes |
| Région | Pays de la Loire (52) |

### Valeurs manquantes après la jointure

| Colonne | Valeurs manquantes |
|---|---:|
| uai | 0 |
| secteur | 0 |
| taux_men_total | 0 |
| va_men_total | 3 |
| ips_voie_gt | 0 |

### Indicateurs par secteur

| Secteur | Nb de lycées | Taux de mention moyen (%) | IPS moyen | Valeur ajoutée moyenne |
|---|---:|---:|---:|---:|
| Privé sous contrat | 63 | 72.5 | 125.6 | -1.7 |
| Public | 69 | 61.1 | 115.4 | -4.1 |

**Corrélation entre l'IPS et le taux de mention : 0.68**

### Taux de mention selon l'IPS par secteur

![Taux de mention selon l'IPS par secteur](figures/nuage-ips-mentions.png)

### IPS moyen par tranche d'IPS et par secteur

| tranche d'IPS   |   privé sous contrat |   public |
|:----------------|---------------------:|---------:|
| moins de 110    |                 52.7 |     54.2 |
| 110 à 125       |                 71.1 |     62.3 |
| 125 à 140       |                 74.5 |     69.4 |
| plus de 140     |                 81.5 |     85   |

![Taux de mention moyen par tranche d'IPS](figures/tranches-ips.png)

### Restitution 
Au bac 2025, dans les 132 lycées généraux et technologiques du pays de la loire, le taux de mentions moyen est de 66.5%, plus precisemment 72.5 dans les lycées privés sous contrat et 61.1 % dans les lycées publics ; à IPS comparable, cet écart se réduit sans disparaître : le privé reste devant de 8,8 points dans la tranche 110 à 125 et de 5,1 points dans la tranche 125 à 140. Aux extrémités, le public passe légèrement devant, mais ces tranches comptent trop peu de lycées pour conclure. La valeur ajoutée moyenne est négative dans les deux secteurs, mais tout de même plus dans le public.