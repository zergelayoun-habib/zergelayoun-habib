# Sales Intelligence — Pilotage de la performance commerciale

**Power BI Desktop · Power Query M · DAX · Modélisation · Données synthétiques**

Projet de démonstration réalisé avec assistance IA. La première page du rapport natif a été ouverte dans Power BI Desktop sous Windows le 31 décembre 2026 ; les cartes et graphiques affichent les données. La seconde page et les interactions restent à contrôler. Aucune publication Power BI Service ni fichier PBIX testé n'est nécessaire pour consulter le projet source.

## Objectif | Business objective

Suivre la performance commerciale d'une entreprise fictive : chiffre d'affaires net, marge, rentabilité, volume des commandes, évolution mensuelle et performance des régions, catégories, canaux et produits.

An interactive native Power BI report for business performance analysis, using a reproducible synthetic dataset.

## Rapport Power BI | Native report

**[Télécharger le projet Power BI complet (.zip)](SalesIntelligence_PowerBI.zip)** · [Sources PBIP/PBIR/TMSL](native/)

1. Extraire entièrement l'archive.
2. Ouvrir `SalesIntelligence.pbip` avec Power BI Desktop.
3. Cliquer sur **Actualiser** si nécessaire. Les données sont intégrées à la requête M : aucun compte ni chemin de fichier externe n'est requis.
4. Filtrer l'année 2026 pour comparer les résultats de référence. Le [thème optionnel](theme.json) peut être importé via Affichage > Thèmes.

Deux pages :
- **Synthèse commerciale** : quatre indicateurs, filtres année/région/catégorie/canal, évolution du CA et comparaison N-1, catégories, régions et canaux.
- **Analyse des ventes** : panier moyen, unités vendues, coût et marge, classement et rentabilité des produits.

## Résultats de référence | Key metrics

| Indicateur | 2025–2026 | 2026 |
|---|---:|---:|
| Chiffre d'affaires HT | 175 252,75 € | 102 389,20 € |
| Marge brute | 73 132,75 € | 42 668,20 € |
| Taux de marge brute | 41,73 % | 41,67 % |
| Commandes | 596 | 328 |

Ces chiffres sont calculés à partir de données fictives. Les cartes Power BI affichent des valeurs arrondies. Une ligne correspond à une commande ; le coût exclut les autres charges et taxes.

## Architecture technique | Data model

- **Ventes** : 596 transactions, 12 colonnes, quatre régions, trois catégories, deux canaux.
- **Calendrier** : table de dates 2025–2026, relation 1-à-plusieurs active vers Ventes.
- **Power Query M** : chargement du CSV intégré, typage des données et génération du calendrier.
- **DAX** : neuf mesures, dont CA, marge brute, taux de marge, panier moyen et comparaison N-1.
- **Power BI Desktop** : 24 définitions de visuels natifs sur deux pages.

## Ressources | Supporting files

- [Données CSV](ventes.csv) · [Script Python](generate_data.py) (simulation reproductible)
- [Requête Power Query M alternative](power-query.m) (import CSV local)
- [Mesures DAX](mesures.dax) · [Thème Power BI](theme.json)
- [Démonstration HTML indépendante](dashboard.html) (alternative web, non Power BI)
- [Aperçu analytique Python](preview.png) (illustration Matplotlib, **pas** une capture Power BI)

## Documentation Microsoft

- [Projets Power BI Desktop](https://learn.microsoft.com/fr-fr/power-bi/developer/projects/projects-overview)
- [Dossier de rapport Power BI](https://learn.microsoft.com/fr-fr/power-bi/developer/projects/projects-report)
- [Modèle sémantique Power BI](https://learn.microsoft.com/fr-fr/power-bi/developer/projects/projects-dataset)
- [Fonction DAX DIVIDE](https://learn.microsoft.com/fr-fr/dax/divide-function-dax)

[Retour au portfolio](../../README.md)
