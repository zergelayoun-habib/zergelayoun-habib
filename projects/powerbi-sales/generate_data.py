"""Generate the reproducible synthetic sales dataset; standard library only."""
import csv, random, calendar
from pathlib import Path
random.seed(271)
root=Path(__file__).parent
products={'Technologie':[('Casque audio',89,48),('Écran 24 pouces',219,131),('Clavier',59,27)],'Maison':[('Lampe',49,24),('Chaise',129,75),('Étagère',149,83)],'Sport':[('Tapis fitness',39,16),('Sac de sport',65,31),('Haltères',79,38)]}
regions=['Nord','Sud','Est','Ouest']; channels=['En ligne','Magasin']
rows=[]
for year in [2025,2026]:
 for month in range(1,13):
  count=20+int(month in (6,7,11,12))*7+(5 if year==2026 else 0)
  for n in range(count):
   cat=random.choices(list(products),[.44,.32,.24])[0]
   prod,price,cost=random.choice(products[cat]); q=random.randint(1,5); disc=random.choice([0,0,0.05,0.1,0.15])
   rows.append([f'S{len(rows)+1:04d}',f'{year}-{month:02d}-{random.randint(1,calendar.monthrange(year,month)[1]):02d}',random.choice(regions),random.choice(channels),cat,prod,q,price,cost,disc,round(q*price*(1-disc),2),q*cost])
with (root/'ventes.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['Commande','Date','Region','Canal','Categorie','Produit','Quantite','PrixUnitaire','CoutUnitaire','Remise','CA','Cout']);w.writerows(rows)
print(len(rows),'transactions simulées')
