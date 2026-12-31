# Sales Intelligence — Pilotage de la performance commerciale

**Projet de démonstration BI · données synthétiques · réalisé avec assistance IA**

![Aperçu statique calculé à partir du jeu de données fictif](preview.png)

> Cet aperçu a été généré avec Python/Matplotlib ; il ne s'agit pas d'une capture de Power BI. Le tableau de bord interactif HTML est disponible localement, et les éléments ci-dessous permettent de construire le rapport dans Power BI Desktop. Aucun fichier .pbix n'est fourni ni présenté comme validé.

## Objectif | Business objective

Construire un tableau de bord de suivi des ventes : chiffre d'affaires net, marge brute, rentabilité, volume de commandes, comparaisons temporelles et performance des régions, catégories, canaux et produits.

This demonstration explores revenue, gross margin, orders, year-over-year performance and sales mix using a reproducible synthetic dataset.

## Aperçu des résultats (2026, tous filtres)

| Indicateur | Valeur |
|---|---:|
| Chiffre d'affaires HT | 102 389,20 € |
| Marge brute | 42 668,20 € |
| Taux de marge brute | 41,67 % |
| Commandes | 328 |

Ces résultats ne représentent aucune entreprise réelle. Le jeu couvre 596 transactions simulées (2025–2026), une ligne par commande, neuf produits, quatre régions et deux canaux. Le chiffre d'affaires net est calculé après remise ; le coût exclut les autres charges et taxes.

## Livrables

- [Tableau de bord interactif HTML](dashboard.html) — télécharger le fichier et l'ouvrir dans un navigateur. Filtres : année, région, catégorie et canal ; export CSV filtré.
- [Données CSV](ventes.csv) — données d'entrée pour Power BI.
- [Script de génération Python](generate_data.py) — simulation reproductible, graine fixe.
- [Requête Power Query M](power-query.m) — import et typage des données.
- [Mesures DAX](mesures.dax) — indicateurs et comparaison N-1.
- [Thème Power BI](theme.json) — palette et couleurs du rapport.
- [Aperçu statique](preview.png) — chiffres calculés à partir des données.
- [Test de logique JavaScript](test_dashboard.js) — validation des calculs et filtres via un DOM simulé ; pas un test de rendu navigateur.

## Reproduire le rapport dans Power BI Desktop

1. Télécharger `ventes.csv`, puis choisir **Accueil > Obtenir des données > Texte/CSV**. Renommer la table **Ventes**. Vérifier Date (date), Quantite (entier), Remise (décimal) et les montants (décimal fixe). Le fichier est séparé par des virgules et utilise le point décimal ; la requête M fournie permet d'appliquer les types avec la culture en-US.
2. Créer la table DAX **Calendrier** fournie dans `mesures.dax`. Marquer cette table comme table de dates avec la colonne Date ; relier Calendrier[Date] à Ventes[Date] (1 à plusieurs, sens simple). Trier Mois par NumeroMois.
3. Créer chaque mesure DAX individuellement. Configurer CA, coût et marge en euros, taux de marge et variation en pourcentage, commandes et unités en entier. Adapter les séparateurs DAX si les paramètres régionaux l'exigent.
4. Importer `theme.json` depuis **Affichage > Thèmes > Parcourir les thèmes**.
5. Créer une page au format 16:9 et ajouter les visuels ci-dessous.

| Zone | Visuel | Champs |
|---|---|---|
| Bandeau | 4 cartes | CA HT, Marge brute, Taux de marge, Commandes |
| Filtres | 4 segments | Année, Region, Categorie, Canal |
| Évolution | Graphique en courbes | Mois, CA HT, CA N-1 |
| Catégories | Barres horizontales | Categorie, CA HT |
| Produits | Tableau, top 5 | Produit, CA HT, Marge brute, Unités vendues |
| Répartition | Barres | Region, Canal, CA HT |

Filtrer sur Année = 2026 pour comparer les chiffres de référence. Les chiffres de validation sont calculés indépendamment à partir du CSV. Le rapport Power BI n'a pas été exécuté dans Power BI Desktop : vérifier les mesures et la mise en page dans l'application avant de diffuser un .pbix.

## Documentation officielle

- [Connexion aux données dans Power BI Desktop](https://learn.microsoft.com/fr-fr/power-bi/connect-data/desktop-connect-to-data)
- [Sources de données Power BI Desktop](https://learn.microsoft.com/fr-fr/power-bi/connect-data/desktop-data-sources)
- [Fonction DAX DIVIDE](https://learn.microsoft.com/fr-fr/dax/divide-function-dax)

[Retour au portfolio](../../README.md)
