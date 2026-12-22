"""H1, cheap version: does the maternal share of new mutations differ by class?
Data: Jonsson et al. 2017 (Nature 549:519), Supplementary Table of de novo mutations
(decode_DNMs.tsv, hg38), with parent of origin in column Phase_combined.
Flanking reference sequence for insertions: Ensembl REST (GRCh38), cached as JSON.

Classes, fixed before the parent-of-origin counts for insertion subclasses were looked at:
  SNV            one base replaced by one base
  deletion       Ref longer than Alt
  insertion      Alt longer than Ref; inserted sequence S = Alt without its first base
    templated      S is a copy of the reference sequence directly beside the insertion point
                   (the L bases after it, or the L bases ending at it), i.e. a tandem duplication
                   or the lengthening of a run or short repeat
    non-templated  every other insertion
Usage: python3 -I h1_test.py decode_DNMs.tsv cache_dir [--fetch]"""
import sys,os,json,collections,urllib.request,time
from math import comb,sqrt
tsv,cache=sys.argv[1],sys.argv[2]
rows=[l.rstrip('\n').split('\t') for l in open(tsv) if not l.startswith('#')]
hdr=rows[0]; rows=rows[1:]; ix={h:i for i,h in enumerate(hdr)}
def cls(r):
    a,b=len(r[ix['Ref']]),len(r[ix['Alt']])
    return 'SNV' if a==1 and b==1 else 'insertion' if b>a else 'deletion' if a>b else 'other'
ins=[r for r in rows if cls(r)=='insertion']
def region(r):
    L=len(r[ix['Alt']])-1; p=int(r[ix['Pos_hg38']]); c=r[ix['Chr']].replace('chr','')
    return f"{c}:{p-L-5}..{p+L+5}",L
cf=os.path.join(cache,'flanks.json'); flank=json.load(open(cf)) if os.path.exists(cf) else {}
if '--fetch' in sys.argv:
    need=sorted({region(r)[0] for r in ins}-set(flank))
    for i in range(0,len(need),50):
        body=json.dumps({"regions":need[i:i+50]}).encode()
        import subprocess   # curl is used because this Python has no certificate store; verification stays on
        for attempt in range(4):
            try:
                out=subprocess.run(["curl","-s","-m","60","-H","Content-Type: application/json","-H","Accept: application/json","-X","POST","--data-binary",body.decode(),"https://rest.ensembl.org/sequence/region/human"],capture_output=True,text=True).stdout
                for d in json.loads(out): flank[d['query']]=d['seq'].upper()
                break
            except Exception as e: time.sleep(3*(attempt+1))
        json.dump(flank,open(cf,'w')); time.sleep(0.4)
    print('flanks cached:',len(flank),'of',len({region(r)[0] for r in ins}))
def sub(r):
    reg,L=region(r); s=flank.get(reg)
    if s is None: return None
    S=r[ix['Alt']][1:].upper(); a=L+5            # index of the anchor base in the fetched window
    if len(r[ix['Ref']])!=1 or s[a]!=r[ix['Ref']].upper(): return 'not classified (reference allele longer than one base)'
    return 'templated' if (s[a+1:a+1+L]==S or s[a+1-L:a+1]==S) else 'non-templated'
def fisher(a,b,c,d):
    n=a+b+c+d; r1=a+b; c1=a+c; from math import lgamma,exp
    lc=lambda n,k: lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
    pm=lambda x: exp(lc(r1,x)+lc(n-r1,c1-x)-lc(n,c1)); p0=pm(a)
    return min(1.0,sum(pm(x) for x in range(max(0,c1-(n-r1)),min(r1,c1)+1) if pm(x)<=p0*(1+1e-9)))
def wilson(k,n,z=1.96):
    if n==0: return (0,0)
    p=k/n; d=1+z*z/n; c=p+z*z/(2*n); h=z*sqrt(p*(1-p)/n+z*z/(4*n*n)); return ((c-h)/d,(c+h)/d)
groups=collections.OrderedDict()
def add(name,r):
    g=groups.setdefault(name,[0,0,0]); ph=r[ix['Phase_combined']]
    g[0]+= ph=='mother'; g[1]+= ph=='father'; g[2]+=1
for r in rows:
    c=cls(r); add(c,r)
    if c=='insertion':
        s=sub(r)
        if s: add('  insertion, '+s,r)
        L=len(r[ix['Alt']])-1
        add('  insertion, 1 base' if L==1 else '  insertion, 2 to 9 bases' if L<10 else '  insertion, 10 bases or more',r)
        if s=='non-templated' and L>=2: add('  non-templated, 2 bases or more',r)
sm,sf,_=groups['SNV']
print(f"{'class':34s} {'all':>7s} {'phased':>7s} {'maternal':>9s} {'share':>7s}  95% interval   P vs SNV")
for k,(m,f,n) in groups.items():
    if m+f==0: print(f"{k:34s} {n:7d} {0:7d}"); continue
    lo,hi=wilson(m,m+f); p='' if k=='SNV' else f"{fisher(m,f,sm,sf):.3f}"
    print(f"{k:34s} {n:7d} {m+f:7d} {m:9d} {100*m/(m+f):6.1f}%  {100*lo:4.1f} to {100*hi:4.1f}%   {p}")
tot_m=sum(r[ix['Phase_combined']]=='mother' for r in rows); tot_f=sum(r[ix['Phase_combined']]=='father' for r in rows)
print(f"\ncontrol: all phased mutations {tot_m} maternal, {tot_f} paternal (sum {tot_m+tot_f}; published total with a parent assigned: 42,961)")
print("phasing rate: SNV %.1f%%, insertion %.1f%%, deletion %.1f%%"%tuple(100*(groups[k][0]+groups[k][1])/groups[k][2] for k in('SNV','insertion','deletion')))
# what a maternal excess would need to look like to be seen
nt=groups.get('  insertion, non-templated',[0,0,0]); n=nt[0]+nt[1]
if n:
    p0=sm/(sm+sf)
    from math import exp,lgamma
    def tail(k): return sum(exp(lgamma(n+1)-lgamma(i+1)-lgamma(n-i+1))*p0**i*(1-p0)**(n-i) for i in range(k,n+1))
    k=next(k for k in range(n+1) if tail(k)<0.025)
    print(f"with {n} phased non-templated insertions, a maternal count of {k} or more ({100*k/n:.0f}%) would have been a significant excess over the SNV share of {100*p0:.1f}%")
