# The defensin test

*Run by Claude, Anthropic's AI model, on 21 December 2026 at the author's request. The test was proposed by Claude. This is a check on published data, not a new experiment.*

## The question

The Icelandic family study ([Jónsson et al. 2017](https://doi.org/10.1038/nature24018)) found that new mutations inherited from the mother are far more frequent in a stretch at the start of chromosome 8 than elsewhere, and more so as the mother ages. That stretch holds the main cluster of defensin genes, which make proteins that kill bacteria. The question is whether the mutations fall at the defensin genes more often than the genes' share of the sequence predicts.

## The answer

**No.** There is no excess of new mutations at the defensin genes, from the mother or from either parent. The mother's excess sits two to five million bases away, on one very large gene, *CSMD1*.

## What was counted

All 1,152 new mutations the study reported in the first 20 million bases of chromosome 8, of which 282 were traced to the mother and 312 to the father. "At a defensin gene" means inside one of the 28 defensin genes or within 10,000 bases of it. That definition, and the wider and narrower ones in the results file, were fixed before any count at the genes was looked at.

| | At the defensin genes | Expected from their share of the sequence |
| --- | ---: | ---: |
| **Duplicated sequence removed** (the genes and flanks are 0.82% of what is left) | | |
| From the mother | 1 of 272 | 2.2 |
| From the mother, of the C>G kind the study highlights | 0 of 59 | 0.5 |
| From the father | 3 of 294 | 2.4 |
| From either parent or untraced | 7 of 1,096 | 9.0 |
| **All sequence** (2.67%) | | |
| From the mother | 1 of 282 | 7.5 |
| From either parent or untraced | 10 of 1,152 | 30.8 |

With duplicated sequence removed the counts are what chance gives. In all sequence there are fewer mutations at the genes than expected, from both parents alike, which is what poor detection in duplicated sequence would produce.

Where the mother's mutations are:

| Gene | Length | From the mother | From the father |
| --- | ---: | ---: | ---: |
| *CSMD1* | 2.06 million bases | 88 | 40 |
| Everything else in the 20 million bases | | 194 | 272 |

*CSMD1* is a tenth of the stretch and carries 31% of the mother's mutations. Between 2.9 and 6.0 million bases lie 112 of the 282.

## The other two chromosomes

Run the same day at the author's request. The study marks the same excess on chromosome 9 (roughly its first 31 million bases) and at both ends of chromosome 16. What they hold, and where the mother's mutations sit:

| Stretch | Protein-coding genes | Gene holding most of the mother's mutations | Its length | Its share of the mother's mutations |
| --- | ---: | --- | ---: | ---: |
| Chromosome 8, 0 to 20 million | 127 | *CSMD1* | 2.06 million bases | 88 of 282 |
| Chromosome 16, 2 to 14 million | 141 | *RBFOX1* | 2.47 million bases | 58 of 138 |
| Chromosome 9, 0 to 32 million | 100 | *PTPRD* | 2.30 million bases | 34 of 240 |
| Chromosome 16, 71 to 90 million | 162 | *CDH13* | 1.17 million bases | 18 of 188 |

In every stretch the gene at the top is the longest or nearly the longest gene there, and the three strongest are each over two million bases, among the longest genes in the genome. Their functions have nothing obvious in common: a complement inhibitor, a regulator of RNA splicing, a receptor at nerve junctions, a cell-adhesion protein. Chromosome 9 also holds the cluster of 17 interferon genes, at about 21 million bases, and the mother's mutations show no excess there (5 from the mother, 17 from the father in that million bases). Output in [results_9_16.txt](results_9_16.txt); script [regions_9_16.py](regions_9_16.py).

## Limits

- **The test cannot see inside the defensin blocks.** About four fifths of the defensin sequence is duplicated, and the study reports few mutations of any kind there: 17 in the million bases that hold 17 of the genes, 2 from the mother and 9 from the father. The study's own list of enriched windows leaves that window out. So the result covers the unique sequence at and beside the genes, not the duplicated genes themselves.
- **The numbers at the genes are small.** With one maternal mutation where 2.2 were expected, the data rule out an excess of more than about twofold at the genes in unique sequence, and no more than that.
- **Share of sequence is a rough expectation.** It ignores differences in base composition and in how well each part of the stretch was sequenced. The father's mutations, counted in the same places, are the check on that, and they show no deficit in unique sequence.
- **Gene positions** are from Ensembl (GRCh38), **duplicated sequence** from the UCSC segmental duplications track, both read on 21 December 2026.

## To run it again

The data are not kept here. Download them from the publisher and the two catalogues:

1. Supplementary Table 4 of the study (`decode_DNMs.tsv`, inside the supplementary archive on the article page).
2. Genes: `https://rest.ensembl.org/overlap/region/human/8:1-5000000?feature=gene` and the next three 5-million-base steps, saved as JSON in one folder.
3. Duplicated sequence: `https://api.genome.ucsc.edu/getData/track?genome=hg38;track=genomicSuperDups;chrom=chr8;start=0;end=22000000`
4. Gaps: `https://api.genome.ucsc.edu/getData/track?genome=hg38;track=gap;chrom=chr8;start=0;end=20000000`

```
python3 defensin_test.py decode_DNMs.tsv ensembl_folder segdup.json gap.json
```

The full output is in [results.txt](results.txt).
