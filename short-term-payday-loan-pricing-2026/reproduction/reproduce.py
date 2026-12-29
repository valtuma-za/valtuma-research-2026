import csv,collections
def load(f):
 with open(f,encoding='utf8',newline='') as r:return list(csv.DictReader(r))
data=load('data.csv');matrix=load('matrix.csv')
for r in load('metrics.csv'):
 cohort=r['cohort']; members={x['candidate_id'] for x in data if (cohort!='identified_SOFOM_ENR' or x.get('segment')=='identified_SOFOM_ENR') and (cohort!='proposed_direct_product' or x['product_cohort']=='selected_secondary_cohort')}
 c=collections.Counter(x['status'] for x in matrix if x['candidate_id'] in members and x['subcriterion']==r['metric'])
 for status in 'DPUMX':assert c[status]==int(r[status])
 n=sum(c[x] for x in 'DPUM');assert n==int(r['n_applicable'])
 print(cohort,r['metric'],dict(c),'D%',round(100*c['D']/n,2))
