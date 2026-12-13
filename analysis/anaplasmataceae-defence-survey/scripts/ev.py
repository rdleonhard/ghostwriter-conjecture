import json,os,csv
rows=json.load(open('wolb/targets.json')); meta={r['acc']:r for r in rows}
fam={'Wolbachia','Anaplasma','Ehrlichia','Neorickettsia','Neoehrlichia','Candidatus'}
def ev(acc):
    f=f"dfout/{acc}/{acc}_defense_finder_hmmer.tsv"
    out=[]
    if os.path.exists(f):
        for r in csv.DictReader(open(f),delimiter='\t'):
            out.append(r)
    return out
import statistics
for label,keys in [('cas3_I_2',['cas3_I_2']),('DRT2__RmuC',['DRT2__RmuC']),('Gabija__GajB',['Gabija__GajB'])]:
    vals=[]; cov=[]
    for acc,m in meta.items():
        if m['genus'] not in fam: continue
        for r in ev(acc):
            g=r.get('gene_name','')
            if any(k in g for k in keys):
                try: vals.append(float(r.get('i_eval') or r.get('i_evalue')))
                except: pass
                try: cov.append(float(r.get('hit_profile_cov') or 0))
                except: pass
    if vals:
        vals.sort()
        print(f"{label}: n={len(vals)} best i_eval={vals[0]:.1e} median={statistics.median(vals):.1e} worst={vals[-1]:.1e} median_profile_cov={statistics.median(cov) if cov else 'na'}")
# control comparison
print("\nControls, same profiles:")
for acc in ['GCF_000005845.2','GCF_000006785.2']:
    for r in ev(acc):
        if 'cas3' in r.get('gene_name','') or 'cas9' in r.get('gene_name',''):
            print(f"  {acc} {r.get('gene_name')} i_eval={r.get('i_eval')} cov={r.get('hit_profile_cov')}")
