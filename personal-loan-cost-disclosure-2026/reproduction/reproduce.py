# Python 3, standard library only. Run from this directory.
import csv, collections
from decimal import Decimal
with open('matrix.csv',encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
with open('data.csv',encoding='utf-8',newline='') as f: data=list(csv.DictReader(f))
for cohort, members in [('catalogue_brand_audit',{r['candidate_id'] for r in data}),('selected_secondary_cohort',{r['candidate_id'] for r in data if r['product_cohort']=='selected_secondary_cohort'})]:
 groups=collections.defaultdict(collections.Counter)
 for r in rows:
  if r['candidate_id'] in members:
   for label in ('all_applicable_subcriteria',r['category'],r['subcriterion']):groups[label][r['status']]+=1
 print(cohort, 'brands:',len(members))
 for k,c in groups.items():
  n=sum(c[x] for x in 'DPUM'); print(k,dict(c),'applicable',n,'D%',round(100*c['D']/n,2) if n else None,'D+P%',round(100*(c['D']+c['P'])/n,2) if n else None)
with open('scenarios.csv',encoding='utf-8',newline='') as f:
 for r in csv.DictReader(f):
  p,t=Decimal(r['principal']),Decimal(r['total'])
  assert t-p==Decimal(r['cost'])
  assert ((t-p)/p*100).quantize(Decimal('.01'))==Decimal(r['effective_cost_pct'])
  print(r['candidate_id'],r['scenario_id'],'difference',t-p,'percentage',r['effective_cost_pct'])
