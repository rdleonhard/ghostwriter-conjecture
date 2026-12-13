import json,os,re,gzip
from collections import Counter,defaultdict
rows=json.load(open('wolb/targets.json')); meta={r['acc']:r for r in rows}
cats=[('phage structural',r'portal|terminase|capsid|baseplate|tail (fib|sheath|tube)|major head|phage.*structural|prohead'),
      ('phage integrase/recombinase',r'integrase|site-specific recombinase|tyrosine recombinase|serine recombinase|resolvase|recombinase'),
      ('transposase/IS',r'transposase|insertion sequence|IS[0-9]{2,4} family|DDE'),
      ('reverse transcriptase',r'reverse transcriptase|group II intron|maturase|RNA-directed DNA pol'),
      ('phage (named)',r'\bphage\b|prophage'),
      ('ankyrin repeat',r'ankyrin'),
      ('cif / CI factor',r'cytoplasmic incompatibility|\bcifA\b|\bcifB\b|CidA|CidB'),
      ('recombination (host)',r'\brecA\b|recombination protein Rec|RuvC|RuvA|RuvB|\bmutS\b|\bmutL\b')]
pats=[(n,re.compile(p,re.I)) for n,p in cats]
groups=defaultdict(lambda: defaultdict(int))     # group -> cat -> genomes with >=1
counts=defaultdict(lambda: defaultdict(int))     # group -> cat -> total proteins
gtot=Counter()
for acc,m in meta.items():
    f=f"wolb/faa/{acc}.faa"
    if not os.path.exists(f): continue
    g=m['genus']; gtot[g]+=1
    hdr=[l for l in open(f, errors='ignore') if l.startswith('>')]
    for n,p in pats:
        k=sum(1 for h in hdr if p.search(h))
        if k: groups[g][n]+=1; counts[g][n]+=k
order=['Wolbachia','Rickettsia(cmp)','Anaplasma','Ehrlichia','CONTROL+']
print(f"{'category':<30}"+''.join(f"{g.replace('(cmp)','*'):>18}" for g in order))
print(f"{'':<30}"+''.join(f"{'(n='+str(gtot[g])+')':>18}" for g in order))
for n,_ in pats:
    row=f"{n:<30}"
    for g in order:
        gw=groups[g][n]; tp=counts[g][n]
        row+=f"{str(gw)+' gnm / '+str(tp)+' prot':>18}"
    print(row)
print("\n* Rickettsia = complete genomes only. 'gnm' = genomes with >=1 such protein.")
