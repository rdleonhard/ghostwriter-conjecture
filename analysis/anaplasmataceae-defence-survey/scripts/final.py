import csv
from collections import Counter,defaultdict
per=list(csv.DictReader(open('results_per_genome.tsv'),delimiter='\t'))
for p in per: p['n_systems']=int(p['n_systems']); p['n_cas']=int(p['n_cas'])
fam={'Wolbachia','Anaplasma','Ehrlichia','Neorickettsia','Neoehrlichia','Candidatus'}
def blk(name,sel):
    v=[p for p in per if sel(p)]
    if not v: return
    n=len(v); ws=sum(1 for p in v if p['n_systems']>0); wc=sum(1 for p in v if p['n_cas']>0)
    print(f"{name:<40} n={n:<5} >=1 system={ws:<4} ({100*ws/n:4.1f}%)  CRISPR={wc}")
print("=== HEADLINE ===")
blk("Wolbachia, all assemblies", lambda p:p['genus']=='Wolbachia')
blk("Wolbachia, complete genomes only", lambda p:p['genus']=='Wolbachia' and p['level']=='Complete Genome')
blk("Anaplasmataceae (all genera)", lambda p:p['genus'] in fam)
blk("Anaplasmataceae, complete only", lambda p:p['genus'] in fam and p['level']=='Complete Genome')
blk("Rickettsia, complete genomes", lambda p:p['genus']=='Rickettsia(cmp)')
blk("Positive controls", lambda p:p['genus']=='CONTROL+')
print("\n=== SYSTEM TYPES, WOLBACHIA ONLY ===")
c=Counter()
for p in per:
    if p['genus']=='Wolbachia' and p['types']:
        for t in p['types'].split(';'): c[t]+=1
for t,n in c.most_common(): print(f"  {t:<24}{n} genomes")
print("\n=== SYSTEM TYPES, RICKETTSIA ===")
c2=Counter()
for p in per:
    if p['genus']=='Rickettsia(cmp)' and p['types']:
        for t in p['types'].split(';'): c2[t]+=1
for t,n in c2.most_common(): print(f"  {t:<24}{n} genomes")
print("\n=== ASSEMBLY LEVEL BREAKDOWN, WOLBACHIA ===")
lv=Counter(p['level'] for p in per if p['genus']=='Wolbachia')
for k,v in lv.most_common(): print(f"  {k:<20}{v}")
