"""Write the two per-genome tables the figures are drawn from.

mobile_per_genome.tsv  annotation-keyword counts per proteome (same patterns as mobile.py)
cas3_hits.tsv          every raw cas3 HMM profile hit, with i-E-value and profile coverage

Run from the directory that holds wolb/ and dfout/ (see README).
"""
import csv, json, os, re

rows = json.load(open('wolb/targets.json'))
CATS = [('phage_structural', r'portal|terminase|capsid|baseplate|tail (fib|sheath|tube)|major head|phage.*structural|prohead'),
        ('integrase_recombinase', r'integrase|site-specific recombinase|tyrosine recombinase|serine recombinase|resolvase|recombinase'),
        ('transposase_IS', r'transposase|insertion sequence|IS[0-9]{2,4} family|DDE'),
        ('reverse_transcriptase', r'reverse transcriptase|group II intron|maturase|RNA-directed DNA pol'),
        ('phage_named', r'\bphage\b|prophage'),
        ('ankyrin_repeat', r'ankyrin'),
        ('cif_CI_factor', r'cytoplasmic incompatibility|\bcifA\b|\bcifB\b|CidA|CidB'),
        ('host_recombination', r'\brecA\b|recombination protein Rec|RuvC|RuvA|RuvB|\bmutS\b|\bmutL\b')]
PATS = [(n, re.compile(p, re.I)) for n, p in CATS]

with open('mobile_per_genome.tsv', 'w', newline='') as fh:
    w = csv.writer(fh, delimiter='\t')
    w.writerow(['acc', 'genus', 'level', 'n_proteins'] + [n for n, _ in CATS])
    for m in rows:
        f = f"wolb/faa/{m['acc']}.faa"
        if not os.path.exists(f):
            continue
        hdr = [l for l in open(f, errors='ignore') if l.startswith('>')]
        w.writerow([m['acc'], m['genus'], m['level'], len(hdr)] +
                   [sum(1 for h in hdr if p.search(h)) for _, p in PATS])

with open('cas3_hits.tsv', 'w', newline='') as fh:
    w = csv.writer(fh, delimiter='\t')
    w.writerow(['acc', 'genus', 'hit_id', 'gene_name', 'i_eval', 'hit_score', 'hit_profile_cov', 'in_called_system'])
    for m in rows:
        acc = m['acc']
        f = f"dfout/{acc}/{acc}_defense_finder_hmmer.tsv"
        g = f"dfout/{acc}/{acc}_defense_finder_genes.tsv"
        if not os.path.exists(f):
            continue
        called = set()
        if os.path.exists(g):
            called = {r['hit_id'] for r in csv.DictReader(open(g), delimiter='\t')}
        for r in csv.DictReader(open(f), delimiter='\t'):
            if r['gene_name'].startswith('cas3'):
                w.writerow([acc, m['genus'], r['hit_id'], r['gene_name'], r['i_eval'], r['hit_score'],
                            r['hit_profile_cov'], 'yes' if r['hit_id'] in called else 'no'])
