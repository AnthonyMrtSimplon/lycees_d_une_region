# Projet brief_6_bis
On choisit une région (Pays de la loire) et on regarde si les lycées privés font mieux que les lycées publics.
Mieux en terme de resultats des lycées en prenant en compte les ips

## Mes données
Deux fichiers : fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv et fr-en-ips-lycees-ap2023.csv
Ce qu'elles représentent : l'indice social et les resultats ades eleves.
La source : (DEPP, data.education.gouv.fr)
La licence :(Licence Ouverte 2.0)

Il faut les copier dans le dossier data

## Installer
Dans VS Code > File > Open Folder > brief_6_bis
Puis toujours dans VS Code, aller dans : View > Terminal 
copier coller dedans ce qui suit :
uv venv
uv pip install -r requirements.txt

## Lancer
uv run python main.py

## Resultats
On a bien 0 ligne uai en double dans la table lycee filtrée sur la rentrée 2024-2025 et PDL
On a bien 0 ligne uai en double dans la table resultat filtrée sur l'année 2025
On peut passer au merge sur uai