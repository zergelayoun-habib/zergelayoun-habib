"""Generate a static preview from the same CSV data (not a Power BI screenshot)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib.patches import FancyBboxPatch
root=Path(__file__).parent
d=pd.read_csv(root/'ventes.csv',parse_dates=['Date'])
d['marge']=d.CA-d.Cout
a=d[d.Date.dt.year==2026]; b=d[d.Date.dt.year==2025]
def eur(v): return f'{v:,.0f} €'.replace(',',' ')
def percent(v): return f'{v:.1%}'.replace('.',',')
ink='#172437'; muted='#607187'; blue='#226fbe'; teal='#007d78'; violet='#6948a8'; bg='#f4f7fb'; line='#e4ebf3'
fig=plt.figure(figsize=(14,9),facecolor=bg,dpi=130)
fig.text(.032,.969,'HABIB ZARG AYOUNA · BUSINESS INTELLIGENCE',size=10,weight='bold',color='#386b92')
fig.text(.032,.926,'Performance commerciale',size=29,weight='bold',color=ink)
fig.text(.032,.898,'Chiffre d’affaires, rentabilité et ventes · Aperçu statique des données simulées',size=12,color=muted)
fig.text(.967,.96,'2026   |   Toutes les régions',ha='right',size=11,weight='bold',color=teal)
def panel(x,y,w,h):
 fig.add_artist(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.005,rounding_size=0.009',transform=fig.transFigure,facecolor='white',edgecolor=line,linewidth=1,zorder=0))
def kpi(x,title,value,note):
 panel(x,.758,.218,.108);fig.text(x+.014,.838,title,size=11,weight='bold',color=muted);fig.text(x+.014,.796,value,size=25,weight='bold',color=ink);fig.text(x+.014,.777,note,size=9,color=muted)
ca=a.CA.sum();mg=a.marge.sum()
kpi(.032,'Chiffre d’affaires HT',eur(ca),'Vs 2025 : '+('+' if ca>b.CA.sum() else '')+percent(ca/b.CA.sum()-1))
kpi(.271,'Marge brute',eur(mg),'CA net − coût des ventes')
kpi(.51,'Taux de marge',percent(mg/ca),'Marge / chiffre d’affaires')
kpi(.749,'Commandes',str(len(a)),'Panier moyen : '+eur(ca/len(a)))
def header(x,y,title,sub):
 fig.text(x,y,title,size=14,weight='bold',color=ink);fig.text(x,y-.025,sub,size=10,color=muted)
panel(.032,.386,.557,.345);header(.047,.698,'Évolution mensuelle du CA','Comparaison 2026 / 2025 · en milliers d’euros')
ax=fig.add_axes([.08,.43,.48,.211]);ax.set_facecolor('white')
for df,col,label,ls in [(b,'#a2b3c9','2025','--'),(a,blue,'2026','-')]:
 v=df.groupby(df.Date.dt.month).CA.sum().reindex(range(1,13),fill_value=0)/1000
 ax.plot(range(1,13),v,marker='o',ms=4,lw=2.2,color=col,label=label,ls=ls)
ax.set_xticks(range(1,13),['Jan','Fév','Mar','Avr','Mai','Juin','Juil','Août','Sep','Oct','Nov','Déc']);ax.grid(axis='y',color=line);ax.set_axisbelow(True);ax.tick_params(length=0,labelcolor=muted);ax.spines[:].set_visible(False);ax.legend(loc='upper left',frameon=False,ncols=2,fontsize=9)
panel(.607,.386,.36,.345);header(.622,.698,'CA par catégorie','Contribution des familles de produits')
def bar_panel(bounds,series,col):
 ax=fig.add_axes(bounds);s=series.sort_values();ax.barh(range(len(s)),s.values,color=col,height=.45);ax.set_yticks(range(len(s)),s.index);ax.set_xlim(0,max(s)*1.32);ax.tick_params(length=0,labelcolor=muted,labelsize=10);ax.set_xticks([]);ax.spines[:].set_visible(False)
 for i,v in enumerate(s):ax.text(v+max(s)*.02,i,eur(v),va='center',color=ink,size=10,weight='bold')
bar_panel([.695,.435,.242,.19],a.groupby('Categorie').CA.sum(),blue)
panel(.032,.06,.557,.299);header(.047,.327,'Top 5 des produits','Classés selon leur chiffre d’affaires net')
products=a.groupby('Produit').agg(CA=('CA','sum'),Marge=('marge','sum'),Unités=('Quantite','sum')).sort_values('CA',ascending=False).head()
columns=[.049,.317,.435,.54]
for x,txt in zip(columns,['PRODUIT','CA HT','MARGE','UNITÉS']):
 fig.text(x,.269,txt,color=muted,size=9,weight='bold',ha='left' if x==columns[0] else 'right')
for i,(name,row) in enumerate(products.iterrows()):
 yy=.242-i*.032
 for x,txt in zip(columns,[name,eur(row.CA),eur(row.Marge),str(int(row.Unités))]):fig.text(x,yy,txt,color=ink,size=11,ha='left' if x==columns[0] else 'right')
panel(.607,.06,.36,.299);header(.622,.327,'Répartition par région','CA des quatre régions commerciales')
bar_panel([.692,.103,.25,.16],a.groupby('Region').CA.sum(),teal)
fig.text(.032,.023,'DONNÉES FICTIVES · Aperçu généré depuis ventes.csv (Python / Matplotlib), pas une capture Power BI.',size=9,color=muted)
fig.savefig(root/'preview.png',facecolor=bg,dpi=130)
print('2026:',len(a),round(ca,2),round(mg,2),round(mg/ca,4))
