import json, os, csv
from collections import Counter, defaultdict
rows=json.load(open('wolb/targets.json'))
meta={r['acc']:r for r in rows}
DF='dfout'
per=[]; missing=[]
for acc,m in meta.items():
    f=os.path.join(DF,acc,acc+'_defense_finder_systems.tsv')
    if not os.path.exists(f): missing.append(acc); continue
    types=[]
    with open(f) as fh:
        rd=csv.DictReader(fh, delimiter='\t')
        for r in rd:
            types.append((r.get('type','').strip(), r.get('subtype','').strip()))
    cas=[t for t in types if t[0].upper().startswith('CAS') or 'CRISPR' in (t[0]+t[1]).upper()]
    per.append({'acc':acc,'genus':m['genus'],'name':m['name'],'strain':m['strain'],
                'level':m['level'],'n_systems':len(types),
                'n_cas':len(cas),'cas_subtypes':';'.join(sorted({c[1] or c[0] for c in cas})),
                'types':';'.join(sorted({t[0] for t in types}))})
print("analysed:", len(per), "missing:", len(missing))
if missing[:5]: print("missing examples:", missing[:5])
with open('results_per_genome.tsv','w',newline='') as fh:
    w=csv.DictWriter(fh, fieldnames=list(per[0].keys()), delimiter='\t'); w.writeheader(); w.writerows(per)

print("\n=== SUMMARY BY GROUP ===")
print(f"{'group':<18}{'n':>5}{'with>=1 sys':>13}{'%':>7}{'with CRISPR':>13}{'mean sys':>10}")
g=defaultdict(list)
for p in per: g[p['genus']].append(p)
for k in sorted(g, key=lambda x:-len(g[x])):
    v=g[k]; n=len(v); ws=sum(1 for p in v if p['n_systems']>0); wc=sum(1 for p in v if p['n_cas']>0)
    ms=sum(p['n_systems'] for p in v)/n
    print(f"{k:<18}{n:>5}{ws:>13}{100*ws/n:>6.1f}%{wc:>13}{ms:>10.2f}")

print("\n=== CONTROLS ===")
for p in per:
    if p['genus']=='CONTROL+':
        print(f"  {p['name']}: systems={p['n_systems']} cas={p['n_cas']} [{p['cas_subtypes']}] types={p['types'][:90]}")

print("\n=== ANY WOLBACHIA WITH CRISPR-CAS ===")
hits=[p for p in per if p['genus']=='Wolbachia' and p['n_cas']>0]
print("count:", len(hits))
for p in hits[:20]: print("  ", p['acc'], p['strain'], p['cas_subtypes'])

print("\n=== ANY ANAPLASMATACEAE WITH CRISPR-CAS ===")
fam={'Wolbachia','Anaplasma','Ehrlichia','Neorickettsia','Neoehrlichia','Candidatus'}
hits2=[p for p in per if p['genus'] in fam and p['n_cas']>0]
print("count:", len(hits2))
for p in hits2[:20]: print("  ", p['acc'], p['genus'], p['strain'], p['cas_subtypes'])

print("\n=== WOLBACHIA, COMPLETE GENOMES ONLY ===")
wc=[p for p in per if p['genus']=='Wolbachia' and p['level']=='Complete Genome']
print(f"n={len(wc)} with>=1 system={sum(1 for p in wc if p['n_systems']>0)} with CRISPR={sum(1 for p in wc if p['n_cas']>0)}")

print("\n=== SYSTEM TYPES SEEN IN ANAPLASMATACEAE ===")
c=Counter()
for p in per:
    if p['genus'] in fam and p['types']:
        for t in p['types'].split(';'): c[t]+=1
for t,n in c.most_common(25): print(f"  {t:<30}{n}")
