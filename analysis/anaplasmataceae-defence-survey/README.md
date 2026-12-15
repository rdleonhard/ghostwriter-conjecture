# Defence-system and mobile-element survey of the Anaplasmataceae

Supporting analysis for `evolutionary_mechanism.md`, section 5. Run 13 December 2026.

## What this answers

The paper's section 5 originally carried an open flag: no systematic defence-system
survey of *Wolbachia* or the Anaplasmataceae could be located in the literature, so the
negative claim "no *Wolbachia* genome carries a CRISPR-Cas system" could not be made.
This survey resolves that flag directly, and a second pass inventories the mobile-element
content the first pass does not address.

## Result

No complete CRISPR-Cas system in any of 623 RefSeq Anaplasmataceae genomes, nor in any of
164 complete *Rickettsia* genomes. Zero also holds across the 332 *complete* *Wolbachia*
assemblies, where draft fragmentation cannot conceal a locus. Positive controls recovered
their expected subtypes, so the negative is a property of the genomes and not of the
pipeline.

The mobile-element census cuts the other way and is the more important of the two. Phage
integrases or site-specific recombinases occur in 492/492 *Wolbachia* genomes, transposases
in 98%, reverse transcriptases in 89%. *Wolbachia* is mobile-element rich; what it lacks is
immunity. The two must not be conflated.

See `SURVEY_SUMMARY.txt` for all figures, `results_per_genome.tsv` for per-genome defence-system
calls, `mobile_per_genome.tsv` for the per-genome mobile-element census, and `cas3_hits.tsv` for
every raw *cas3* profile hit. Within the family the mobile-element load is specific to
*Wolbachia*: across the 114 *Anaplasma* and *Ehrlichia* genomes, reverse transcriptases appear
in none and transposases in one.

## Caveats that belong with any use of these numbers

- **System-level calls only.** Raw HMM profile hits are not evidence of a system. Hits to
  `cas3`, `DRT2__RmuC` and `Gabija__GajB` are frequent here and attributable to conserved
  housekeeping proteins. The best `cas3` hit across 214 genomes scores i-E-value 1.4e-18
  against 3.9e-143 for the authentic *E. coli* locus.
- **The mobile-element census is annotation keywords, not validated domain calls.** Counts
  include probable pseudogenes, abundant in this genus. Read as candidate inventories.
- **No DGR models exist in DefenseFinder** (0 of 763 definitions), so the
  diversity-generating retroelement question is untouched by this survey.
- **Proteome-based**, so a system present but unannotated would be missed.
- Homology search cannot detect genuinely novel machinery, which is what the hypothesis
  actually posits.

## Reproducing

Requires Python 3.11+, HMMER 3.4, and `mdmparis-defense-finder` (DefenseFinder 3.0.0 with
defense-finder-models 3.1.0 and CasFinder 3.1.0).

```
pip install mdmparis-defense-finder
defense-finder update
python3 scripts/dl.py          # fetch proteomes from NCBI into wolb/faa/
./scripts/sweep.sh             # 4-way parallel DefenseFinder sweep (~1h45m, 790 genomes)
python3 scripts/aggregate.py   # join calls with metadata -> results_per_genome.tsv
python3 scripts/final.py       # headline table by group
python3 scripts/probe.py       # gene-level and raw-profile probes, model inventory
python3 scripts/ev.py          # E-value contrast, candidate hits vs controls
python3 scripts/mobile.py      # mobile-element census from annotation
python3 scripts/tables.py      # per-genome tables: mobile_per_genome.tsv, cas3_hits.tsv
python3 scripts/figures.py     # README figures from the committed tables (needs matplotlib, pandas)
```

`targets.json` and `accessions.txt` pin the exact 790 assemblies used, so the set is
reproducible even as RefSeq grows.

## Composition of the 790

| Group | n | Assembly levels |
| --- | --- | --- |
| *Wolbachia* | 492 | 332 complete, 71 scaffold, 67 contig, 22 chromosome |
| *Rickettsia* | 164 | complete only (comparison group) |
| *Anaplasma* | 68 | all |
| *Ehrlichia* | 46 | all |
| *Neorickettsia*, *Neoehrlichia*, *Candidatus* | 17 | all |
| Positive controls | 3 | *E. coli* K-12 MG1655, *S. pyogenes* SF370, *S. agalactiae* 2603V/R |
