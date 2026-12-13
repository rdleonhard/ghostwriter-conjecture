import json,os,csv
from collections import Counter,defaultdict
rows=json.load(open('wolb/targets.json')); meta={r['acc']:r for r in rows}
fam={'Wolbachia','Anaplasma','Ehrlichia','Neorickettsia','Neoehrlichia','Candidatus'}
# 1. gene-level Cas hits (solo genes that never assembled a system)
print("=== GENE-LEVEL Cas/CRISPR HITS IN ANAPLASMATACEAE (systems need multiple genes) ===")
gc=Counter(); gg=defaultdict(set)
for acc,m in meta.items():
    if m['genus'] not in fam: continue
    f=f"dfout/{acc}/{acc}_defense_finder_genes.tsv"
    if not os.path.exists(f): continue
    for r in csv.DictReader(open(f),delimiter='\t'):
        h=(r.get('type','')+r.get('subtype','')+r.get('gene_name','')).upper()
        if 'CAS' in h or 'CRISPR' in h:
            gc[r.get('gene_name','?')]+=1; gg[r.get('gene_name','?')].add(acc)
print("  none" if not gc else "")
for k,v in gc.most_common(): print(f"  {k:<40}{v} genomes")

# 2. raw HMM profile hits for Cas, retron, DRT, across the family
print("\n=== RAW HMM PROFILE HITS (unassembled; not evidence of a system) ===")
pat={'Cas':('CAS','CRISPR'),'Retron':('RETRON',),'RT/DRT':('DRT','_RT',' RT'),'Abi':('ABI',)}
cnt=defaultdict(Counter)
for acc,m in meta.items():
    if m['genus'] not in fam: continue
    f=f"dfout/{acc}/{acc}_defense_finder_hmmer.tsv"
    if not os.path.exists(f): continue
    seen=set()
    for r in csv.DictReader(open(f),delimiter='\t'):
        g=r.get('gene_name','') or r.get('hit_id','')
        for lab,keys in pat.items():
            if any(k in g.upper() for k in keys): seen.add((lab,g))
    for lab,g in seen: cnt[lab][g]+=1
for lab in pat:
    tot=sum(cnt[lab].values())
    print(f"  {lab}: {tot} genome-hits across {len(cnt[lab])} profiles")
    for g,n in cnt[lab].most_common(6): print(f"      {g:<36}{n}")

# 3. which models does DefenseFinder even carry? (scope of the negative)
print("\n=== MODELS SEARCHED (does the panel include retrons / DGRs?) ===")
base=os.path.expanduser('~/.macsyfinder/models')
names=[]
for root,dirs,files in os.walk(base):
    for d in dirs:
        if root.endswith('definitions') or 'definitions' in root: names.append(d)
    for fn in files:
        if fn.endswith('.xml'): names.append(fn[:-4])
names=sorted(set(names))
print(f"  total model definitions: {len(names)}")
for kw in ['Retron','DRT','DGR','Cas','Abi','Thoeris','Gao','Septu','Hachiman']:
    m=[n for n in names if kw.lower() in n.lower()]
    print(f"  {kw:<10} -> {len(m)} : {', '.join(sorted(m)[:6])}")
