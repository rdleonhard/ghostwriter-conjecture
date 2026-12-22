"""Do the new mutations in the first 20 Mb of human chromosome 8 fall at the
defensin genes more often than the genes' share of the sequence predicts?

Inputs (not stored in this repository; see README.md for where to get them):
  argv[1]  decode_DNMs.tsv   Supplementary Table 4 of Jonsson et al. 2017 (hg38)
  argv[2]  directory of Ensembl REST "overlap/region" JSON files for 8:1-20,000,000
  argv[3]  UCSC genomicSuperDups JSON for chr8:0-22,000,000 (hg38)
  argv[4]  UCSC gap JSON for chr8:0-20,000,000 (hg38)

The definitions below were fixed before any count at the genes was looked at.
"""
import csv, glob, json, sys
from math import comb, exp, lgamma, log

REGION = (0, 20_000_000)
FLANKS = (0, 10_000, 50_000, 100_000)   # primary: 10,000

def merge(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out

def subtract(iv, cut):
    out = []
    for a, b in iv:
        cur = a
        for c, d in cut:
            if d <= cur or c >= b: continue
            if c > cur: out.append([cur, c])
            cur = max(cur, d)
        if cur < b: out.append([cur, b])
    return out

def clip(iv, lo, hi): return [[max(a, lo), min(b, hi)] for a, b in iv if b > lo and a < hi]
def length(iv): return sum(b - a for a, b in iv)
def inside(pos, iv): return any(a <= pos < b for a, b in iv)

def _pmf(i, n, p):
    if p <= 0: return 1.0 if i == 0 else 0.0
    return exp(lgamma(n+1) - lgamma(i+1) - lgamma(n-i+1) + i*log(p) + (n-i)*log(1-p))
def binom_tail_ge(k, n, p): return min(1.0, sum(_pmf(i, n, p) for i in range(k, n+1)))
def binom_tail_le(k, n, p): return min(1.0, sum(_pmf(i, n, p) for i in range(0, k+1)))

def fisher_two_sided(a, b, c, d):
    n = a+b+c+d; r1 = a+b; c1 = a+c
    def pr(x): return comb(r1, x) * comb(n-r1, c1-x) / comb(n, c1)
    p0 = pr(a); lo = max(0, c1-(n-r1)); hi = min(r1, c1)
    return sum(pr(x) for x in range(lo, hi+1) if pr(x) <= p0 * (1+1e-9))

def mclass(ref, alt):
    if len(ref) != 1 or len(alt) != 1: return 'indel'
    comp = {'A':'T','T':'A','C':'G','G':'C'}
    if ref in 'GA': ref, alt = comp[ref], comp[alt]
    return f'{ref}>{alt}'

def main():
    dnm_path, ens_dir, sd_path, gap_path = sys.argv[1:5]
    genes = {}
    for f in glob.glob(f'{ens_dir}/*.json'):
        for g in json.load(open(f)): genes[g['id']] = g
    pc = [g for g in genes.values() if g['biotype'] == 'protein_coding']
    defs = [g for g in pc if (g.get('external_name') or '').startswith(('DEFA', 'DEFB'))]
    segdup = merge([[d['chromStart'], d['chromEnd']] for d in json.load(open(sd_path))['genomicSuperDups']])
    gaps = merge([[d['chromStart'], d['chromEnd']] for d in json.load(open(gap_path))['gap']])
    dn = []
    with open(dnm_path) as fh:
        r = csv.reader(fh, delimiter='\t'); next(r)
        for x in r:
            if x[0] == 'chr8' and REGION[0] <= int(x[1]) - 1 < REGION[1]:
                dn.append((int(x[1]) - 1, x[15], mclass(x[2], x[3])))
    print(f'defensin genes: {len(defs)}; protein-coding genes in region: {len(set(g.get("external_name") or g["id"] for g in pc))}')
    print(f'new mutations in region: {len(dn)}; maternal {sum(p=="mother" for _,p,_ in dn)}, '
          f'paternal {sum(p=="father" for _,p,_ in dn)}, maternal C>G {sum(p=="mother" and c=="C>G" for _,p,c in dn)}')
    base_all = subtract([list(REGION)], gaps)
    base_uniq = subtract(base_all, segdup)
    print(f'sequence: {length(base_all)/1e6:.2f} Mb without gaps; {length(base_uniq)/1e6:.2f} Mb also without duplicated sequence')
    for label, base in (('ALL SEQUENCE', base_all), ('DUPLICATED SEQUENCE REMOVED', base_uniq)):
        print(f'\n== {label}')
        sub = [(p, ph, c) for p, ph, c in dn if inside(p, base)]
        for flank in FLANKS:
            tgt = merge([[g['start']-1-flank, g['end']+flank] for g in defs])
            tgt = [iv for iv in (subtract([t], subtract([list(REGION)], base)) for t in clip(tgt, *REGION)) for iv in iv]
            share = length(tgt) / length(base)
            print(f' flank {flank:>7,}: target {length(tgt)/1e3:8.1f} kb = {share*100:5.2f}% of sequence')
            for name, sel in (('all', lambda ph, c: True), ('maternal', lambda ph, c: ph == 'mother'),
                              ('paternal', lambda ph, c: ph == 'father'), ('maternal C>G', lambda ph, c: ph == 'mother' and c == 'C>G')):
                s = [p for p, ph, c in sub if sel(ph, c)]
                k = sum(inside(p, tgt) for p in s); n = len(s)
                print(f'    {name:13s} {k:3d} of {n:4d}; expected {n*share:6.2f}; P(>= observed) {binom_tail_ge(k, n, share):.3g}; P(<= observed) {binom_tail_le(k, n, share):.3g}')
            mi = sum(inside(p, tgt) for p, ph, c in sub if ph == 'mother'); mo = sum(ph == 'mother' for _, ph, _ in sub) - mi
            fi = sum(inside(p, tgt) for p, ph, c in sub if ph == 'father'); fo = sum(ph == 'father' for _, ph, _ in sub) - fi
            print(f'    maternal:paternal at genes {mi}:{fi}; elsewhere {mo}:{fo}; Fisher two-sided p = {fisher_two_sided(mi, fi, mo, fo):.3g}')
    print('\n== WHERE THE MATERNAL MUTATIONS ARE: genes by count (gene body, all sequence)')
    rows = []
    for g in pc:
        s = [(ph, c) for p, ph, c in dn if g['start']-1 <= p < g['end']]
        rows.append((sum(ph == 'mother' for ph, _ in s), sum(ph == 'father' for ph, _ in s), len(s), g.get('external_name') or g['id'], (g['end']-g['start'])/1e6, g['start']/1e6))
    for m, f, n, name, L, st in sorted(rows, reverse=True)[:10]:
        print(f'   {str(name):10s} at {st:5.2f} Mb, {L:4.2f} Mb long: maternal {m}, paternal {f}, all {n}')
    tot_m = sum(ph == 'mother' for _, ph, _ in dn)
    print(f'   maternal mutations between 2.9 and 6.0 Mb: {sum(ph=="mother" and 2_900_000 <= p < 6_000_000 for p, ph, _ in dn)} of {tot_m}')
    print('\n== PER MILLION BASES: all, maternal, paternal, maternal C>G, duplicated fraction')
    for w in range(20):
        s = [(ph, c) for p, ph, c in dn if p // 10**6 == w]
        cov = length(clip(segdup, w*10**6, (w+1)*10**6)) / 1e6
        nd = sum(1 for g in defs if g['start'] // 10**6 == w)
        print(f'   {w:2d}-{w+1:<2d} {len(s):4d} {sum(ph=="mother" for ph,_ in s):3d} {sum(ph=="father" for ph,_ in s):3d} {sum(ph=="mother" and c=="C>G" for ph,c in s):3d}  dup {cov:4.2f}  defensin genes {nd}')

if __name__ == '__main__':
    main()
