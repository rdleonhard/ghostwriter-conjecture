"""Which genes hold the mother's new mutations in the enriched stretches of chromosomes 9 and 16?

argv: decode_DNMs.tsv (Supplementary Table 4, Jonsson et al. 2017), the study's
Supplementary Table 12 (enriched 1-Mb windows), a folder of Ensembl gene JSON for
9:1-35,000,000 and one for 16:1-15,000,000 and 16:70,000,001-90,338,345 (GRCh38).
"""
import csv,json,glob,collections,re,sys
flag={}
for l in open(sys.argv[2]).read().split('\n')[1:]:
    if l.strip():
        c,w,f=l.split('\t'); flag[(c,int(w))]=int(f)
comp={'A':'T','T':'A','C':'G','G':'C'}
def cls(r,a):
    if len(r)!=1 or len(a)!=1: return 'indel'
    if r in 'GA': r,a=comp[r],comp[a]
    return r+'>'+a
D=[]
with open(sys.argv[1]) as f:
    r=csv.reader(f,delimiter='\t'); next(r)
    for x in r: D.append((x[0],int(x[1]),x[15],cls(x[2],x[3])))
cnt=collections.Counter((c,p//10**6) for c,p,ph,k in D if ph=='mother' and k=='C>G')
for off,name in ((0,'0-based'),(1,'1-based')):
    e=[cnt.get((c,w-off),0) for (c,w),f in flag.items() if f==1]; n=[cnt.get((c,w-off),0) for (c,w),f in flag.items() if f==0]
    print(name,'mean maternal C>G per window: enriched %.2f, other %.2f'%(sum(e)/len(e),sum(n)/len(n)))
def analyse(chrom,ensdir,lo,hi):
    g={}
    for f in glob.glob(ensdir+'/*.json'):
        for x in json.load(open(f)): g[x['id']]=x
    pc=[x for x in g.values() if x['biotype']=='protein_coding' and x['end']>lo and x['start']<hi]
    dn=[(p,ph,k) for c,p,ph,k in D if c==chrom and lo<=p<hi]
    M=sum(ph=='mother' for _,ph,_ in dn); F=sum(ph=='father' for _,ph,_ in dn)
    print(f'\n=== {chrom} {lo/1e6:.0f}-{hi/1e6:.0f} Mb: protein-coding genes {len(set(x.get("external_name") or x["id"] for x in pc))}; new mutations {len(dn)}, maternal {M}, paternal {F}, maternal C>G {sum(ph=="mother" and k=="C>G" for _,ph,k in dn)}')
    fam=collections.Counter(re.sub(r'\d+[A-Z]?\d*$','',x.get('external_name') or '?') for x in pc)
    print(' gene families with 4+ members:',[(a,b) for a,b in fam.most_common(12) if b>=4])
    rows=[]
    for x in pc:
        s=[ph for p,ph,k in dn if x['start']<=p<=x['end']]
        rows.append((s.count('mother'),s.count('father'),len(s),x.get('external_name'),(x['end']-x['start'])/1e6,x['start']/1e6,(x.get('description') or '').split(' [')[0]))
    print(' genes with most maternal mutations:')
    for m,f,n,nm,L,st,d in sorted(rows,key=lambda r:(r[0],r[2]),reverse=True)[:8]: print(f'   {str(nm):9s} {st:6.2f} Mb, {L:4.2f} Mb long: maternal {m}, paternal {f}, all {n} | {d[:60]}')
    big=[r for r in rows if r[4]>=1.0]; mb=sum(r[0] for r in big)
    print(f' genes of 1 Mb or longer: {[r[3] for r in big]}; they hold {mb} of {M} maternal mutations, and {sum(r[4] for r in big)/((hi-lo)/1e6)*100:.0f}% of the stretch')
    print(' per Mb (maternal/paternal):',' '.join(f'{w}:{sum(1 for p,ph,_ in dn if ph=="mother" and p//10**6==w)}/{sum(1 for p,ph,_ in dn if ph=="father" and p//10**6==w)}' for w in range(lo//10**6,hi//10**6)))
    return pc
pc9=analyse('chr9',  sys.argv[3], 0, 32_000_000)
pc16a=analyse('chr16',sys.argv[4],2_000_000,14_000_000)
pc16b=analyse('chr16',sys.argv[4],71_000_000,90_000_000)
for nm,pc in (('chr9',pc9),('chr16 start',pc16a),('chr16 end',pc16b)):
    kw=[x.get('external_name') for x in pc if re.match(r'(DEF|IFN|C4|CD46|CD55|CR1|CFH|CSMD|MBL|C1Q|C[2-9]$)',x.get('external_name') or '')]
    print(nm,'immune-named genes:',sorted(set(kw)))
