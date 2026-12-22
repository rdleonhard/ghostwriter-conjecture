# The mother's-side test, cheap version

**Leonhard's conjecture predicts that inserted DNA should come through mothers more often than ordinary point mutations do. This is the cheap version of that test, run on public human data. It found no such excess. It is a weak test, and it was described in advance as a test of the split and not of the conjecture.**

Run by Claude on 22 December 2026 at the author's request. The test is [H1 in TESTS.md](../../TESTS.md), where the cheap version and its limits were written down before the run. **The conjecture remains untested. This result neither proves it nor disproves it.**

## The question

Of the new mutations in a child that can be traced to one parent, about a fifth come from the mother. Is that share higher for insertions, and higher still for insertions of sequence that is not a copy of what sits beside it?

## The data

The table of new mutations published with [Jónsson et al. 2017](https://doi.org/10.1038/nature24018) (*Nature* 549:519; data descriptor [here](https://doi.org/10.1038/sdata.2017.115)): 108,778 mutations in 1,548 Icelandic children, of which 42,961 are assigned to a parent. The reference sequence beside each insertion was taken from the Ensembl service (GRCh38).

## The classes

The classes were fixed in the script before the counts for the two kinds of insertion were seen. The overall count for insertions had been seen.

- **Substitution.** One base replaced by one base.
- **Deletion.** Bases removed.
- **Insertion.** Bases added.
  - **Copied.** The added bases repeat the reference sequence directly beside them: a duplication, or one more unit of a repeat.
  - **Not copied.** Every other insertion. This is the nearest this file allows to "sequence with no local template".

## The result

| Class | In the file | Assigned to a parent | From the mother | Mother's share | 95% interval | P against substitutions |
|---|---:|---:|---:|---:|---|---:|
| Substitution | 101,377 | 41,899 | 8,630 | 20.6% | 20.2 to 21.0% | |
| Deletion | 5,330 | 776 | 167 | 21.5% | 18.8 to 24.5% | 0.53 |
| Insertion, all | 2,071 | 286 | 49 | 17.1% | 13.2 to 21.9% | 0.16 |
| Insertion, copied | 1,717 | 240 | 45 | 18.8% | 14.3 to 24.2% | 0.52 |
| Insertion, not copied | 269 | 39 | 3 | 7.7% | 2.7 to 20.3% | 0.047 |
| Insertion, not copied, 2 bases or more | 162 | 24 | 2 | 8.3% | 2.3 to 25.8% | 0.20 |

P values are Fisher's exact test, two-sided, uncorrected. Eighty-five insertions whose reference allele is longer than one base were left unclassified. Full output: [`results.txt`](results.txt).

- **The control reproduced.** The script recovers 8,846 maternal and 34,115 paternal mutations, 42,961 in all, the published total.
- **No maternal excess in insertions.** The mother's share for insertions is 17.1%, against 20.6% for substitutions, and the difference is within chance.
- **The insertions that are not copied lean the other way.** Three of 39 came from the mother. On 39 events and with several classes tested, Claude does not treat that as a finding in either direction.
- **What an excess would have looked like.** With 39 such events, 14 or more from the mother (36%) would have been a significant excess.

## What it does and does not show

- **On the cheap version as written, the predicted split was not found.**
- **The insertions in this file are tiny.** 1,385 of the 2,071 add a single base, and the largest adds 28. The sequencing used short reads, which cannot detect the insertion of a long stretch of new sequence. The conjecture is about that kind of event.
- **Nothing here can be scored as foreign.** A run of a few bases is too short to say where it came from.
- **Few insertions could be traced.** A parent was assigned to 14% of insertions, against 41% of substitutions, and only by the three-generation method.
- **These families are not gaining a new adaptation.** TESTS.md said so before the run: this version tests the split, not the conjecture.
- **"Not copied" is a rough class.** It asks only whether the added bases repeat the sequence directly beside them.

The full version of H1, on long-read sequencing of a lineage that is gaining a new adaptation, has not been run.

## To run it again

```
python3 -I h1_test.py decode_DNMs.tsv cache_dir --fetch
```

`decode_DNMs.tsv` is in the supplementary archive of the 2017 paper and is not copied here. `--fetch` downloads the reference sequence beside each insertion into `cache_dir`. The sequence fetched for this run is kept in [`flanks.json`](flanks.json); put it in `cache_dir` and leave off `--fetch` to reproduce the table without the download.
