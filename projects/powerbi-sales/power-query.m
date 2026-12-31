// Remplacer le chemin par celui du fichier téléchargé.
// Requête M à coller dans l'éditeur avancé de Power Query.
// Nommer cette requête Ventes.
let
    Source = Csv.Document(File.Contents("C:\BI\ventes.csv"),[Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    EnTetes = Table.PromoteHeaders(Source,[PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(EnTetes,{{"Commande",type text},{"Date",type date},{"Region",type text},{"Canal",type text},{"Categorie",type text},{"Produit",type text},{"Quantite",Int64.Type},{"PrixUnitaire",Currency.Type},{"CoutUnitaire",Currency.Type},{"Remise",type number},{"CA",Currency.Type},{"Cout",Currency.Type}},"en-US")
in
    Types
