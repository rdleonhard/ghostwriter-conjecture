# Complex Life as Constructed Substrate

**A testable hypothesis of prokaryotic genome engineering and the Cambrian radiation**

Robert Donald Leonhard, J.D., LL.M. · working paper · posted 3 October 2026, revised 13 December 2026

[![Read the paper](https://img.shields.io/badge/paper-read%20the%20full%20text-257de0)](evolutionary_mechanism.md)
[![Watch the explainer](https://img.shields.io/badge/explainer-2%20min%20on%20YouTube-e0392b?logo=youtube&logoColor=white)](https://www.youtube.com/watch?v=Og4_N5kzqcw)
[![Interactive models](https://img.shields.io/badge/interactive-run%20the%20models-6a4ce2)](https://rdleonhard.github.io/papers/)
[![Genomes surveyed](https://img.shields.io/badge/genomes%20surveyed-790-00a888)](analysis/anaplasmataceae-defence-survey/)
[![Status](https://img.shields.io/badge/status-hypothesis%2C%20untested-8a8f98)](#what-would-prove-it-wrong)

<p align="center"><a href="https://www.youtube.com/watch?v=Og4_N5kzqcw"><img src="media/ghostwriter-hypothesis-preview.webp" alt="The Ghostwriter Hypothesis: a two-minute animated explainer. Click to watch on YouTube." width="100%"></a></p>

<p align="center"><b><a href="https://www.youtube.com/watch?v=Og4_N5kzqcw">▶ Watch "The Ghostwriter Hypothesis" with narration (1:51)</a></b><br><sub>The preview above is silent. Click it, or this link, for the full explainer on YouTube.</sub></p>

> **This paper proposes a test, not a finding.**

## Try it: two models that run in your browser

<p align="center"><a href="https://rdleonhard.github.io/papers/"><img src="figures/model-ci.png" alt="A grid of 8,640 simulated hosts. Two green waves of Wolbachia-infected hosts are spreading outward through a blue uninfected population." width="100%"></a></p>

**[Open the interactive companion →](https://rdleonhard.github.io/papers/)**

- **Model 1, established biology.** A live simulation of cytoplasmic incompatibility, the thing *Wolbachia* is documented to do. Release infected hosts with a click and watch the infection either sweep through the population or collapse below its invasion threshold. The simulation is checked against the published recursion.
- **Model 2, the paper's own prediction.** An exact power calculator for the parent-of-origin test. Set the maternal share you expect and see how many traceable innovations a study would have to score before it could detect it.

These are models, not evidence. A model shows what follows from its assumptions and cannot show that the assumptions hold.

## The question

Most of the relationship between microbes and animals needs no new mechanism. Random mutation and natural selection account for it, and the paper says so before it says anything else.

The novel claim is reserved for a narrow class of events: the large, coordinated functional innovations of which Cambrian body-plan novelty is the type case. For those, and only those, the paper asks whether prokaryotes contribute directed genetic change.

The mechanism proposed is not the transfer of bacterial genes into a host. It is the synthesis of bespoke DNA sequence by a prokaryote and its delivery into host germline DNA. Synthesised sequence need not resemble any bacterial gene, which makes it detectable in principle and makes the existing horizontal-transfer literature largely irrelevant as evidence either way.

## Where the evidence stands

The argument is three links, each labelled with what the evidence actually carries, so that no part of it can be read as established beyond that.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/argument-dark.png">
  <img src="figures/argument-light.png" alt="The argument as a chain of six cards. Link 1, prokaryotes write, edit and target DNA: strongly supported. 2a, sequence crosses into host genomes: documented, usually inert. 2b, a dedicated apparatus installs it: documented, in plants. 2c, installation is addressed: split. 2d, sequence is manufactured for the job: unobserved anywhere. Link 3, crossing is directed and builds adaptive structure: unobserved, the open frontier." width="860">
</picture>

| Link | Proposition | Status |
| --- | --- | --- |
| 1 | Prokaryotes possess sophisticated, underappreciated machinery for writing, editing and targeting DNA | 🟢 **Strongly supported** |
| 2a | Bacterial sequence crosses into eukaryotic host genomes and is sometimes heritable | 🔵 **Documented**, usually inert, occasionally decisive |
| 2b | Sequence is installed by a dedicated, evolved delivery apparatus rather than by accident | 🔵 **Documented, in plants** |
| 2c | Installation is addressed, meaning the insertion site is chosen | 🟡 **Split.** Symbiont access to the animal germline nucleus is documented. Insertion at a chosen site is documented bacterium into bacterium only |
| 2d | The installed sequence is *manufactured* by the prokaryote rather than copied from its own genome | ⚪ **Unobserved anywhere** |
| 3 | Such crossing is directional, targets host genomes, and produces adaptive structure | ⚪ **Unobserved. The open frontier** |

The mechanism needs sequence that a prokaryote manufactured for the job, placed at a chosen address, in an animal. On that specific version, Link 2 stands where Link 3 stands, and the paper does not borrow credibility from the general version. Adaptation looks designed whether or not anything directs it, so the appearance of coordinated innovation is not evidence of direction. Establishing that directedness exists at all comes before proposing a mechanism for it.

## The survey: 790 genomes, one prediction put at risk

A hypothesis like this should name something that can be looked for. The paper does: an addressed editor should carry targeting modules, and published symbiont genomes can be searched for them. *Wolbachia* occupies the oocyte cytoplasm in roughly half of arthropod species, which makes it the best-placed candidate editor in nature. So the search was run on it.

DefenseFinder 3.0.0 (763 model definitions, including 45 Cas, 18 retron and 13 defence-associated reverse transcriptase models) was run over every RefSeq Anaplasmataceae proteome: 492 *Wolbachia*, 68 *Anaplasma*, 46 *Ehrlichia* and 17 others, with 164 complete *Rickettsia* genomes as a reduced-intracellular comparison group and three positive controls.

### 1. No CRISPR-Cas, and almost no immunity of any kind

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/defence-dark.png">
  <img src="figures/defence-light.png" alt="Bar chart of complete defence systems per genome. Free-living controls average 8.0; Rickettsia 0.20; Wolbachia 0.17; Anaplasma 0.06; Ehrlichia 0. CRISPR-Cas is found in 3 of 3 controls and in none of the other 770 genomes shown." width="860">
</picture>

No complete CRISPR-Cas system in any of 623 Anaplasmataceae genomes, nor in any of 164 *Rickettsia* genomes. The zero holds across the 332 *complete* *Wolbachia* assemblies, where draft fragmentation cannot hide a locus. The three controls recovered their expected subtypes, so the negative is a property of the genomes and not of the pipeline.

### 2. The one recurring "cas" signal does not survive inspection

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/cas3-dark.png">
  <img src="figures/cas3-light.png" alt="Strip plot of cas3 profile match strength. All 214 Wolbachia hits fall between 1.2e-17 and 1.4e-18. Authentic cas3 genes in the controls score 2.5e-37, 5.9e-41 and 3.9e-143." width="860">
</picture>

Raw hits to a *cas3* profile turn up in 214 *Wolbachia* genomes, which is exactly the kind of result that gets over-read. None assembles into a system. All 214 fall inside a single order of magnitude, between 1.2e-17 and 1.4e-18, against 3.9e-143 for the authentic *E. coli* locus. That is the signature of one conserved housekeeping helicase family, not of decayed *cas* genes.

### 3. The same genomes are rich in DNA-handling machinery

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/mobile-dark.png">
  <img src="figures/mobile-light.png" alt="Small-multiple bar charts of annotated mobile-element products per genome. Wolbachia: 9.2 integrases or recombinases, 29.5 transposases, 5.6 reverse transcriptases, 17.6 phage structural proteins, 38.8 ankyrin-repeat proteins. Anaplasma plus Ehrlichia: 4.0, 0.2, 0, 6.2, 3.4. Rickettsia: 5.3, 26.1, 0.7, 1.9, 9.7. Free-living controls: 10.7, 14.3, 0, 8.3, 0.7." width="860">
</picture>

A census of annotated protein products in the same 492 *Wolbachia* proteomes finds phage integrases or site-specific recombinases in every one, transposase or IS-element products in 98%, and reverse transcriptases in 89%. Reverse transcriptases are absent from the free-living controls and from all 114 *Anaplasma* and *Ehrlichia* genomes. Transposases appear in one of those 114.

### What the survey does and does not show

**A correction, kept on the record.** The first reading of the CRISPR negative was that the prime suspect carries no sequence-targeting apparatus. That reading was wrong, and it was corrected. DefenseFinder detects anti-phage *immunity*. It has no models for integrases, recombinases or transposases. *Wolbachia* is mobile-element rich; what it lacks is immunity. A lineage that used phage as a tool would be selected against carrying anti-phage immunity, so a sparse defence repertoire is as consistent with the hypothesis as with its denial. The negative is a statement about immunity, not about DNA-handling capacity.

The limits, none of which rescues the hypothesis:

- **Negative for CRISPR-Cas, retrons and defence-associated reverse transcriptases only.** DefenseFinder carries no diversity-generating retroelement models (0 of 763), and DGRs target without an array. That search has not been run.
- **Guide complementarity was not scored.** Whether any targeting module matches host sequence rather than phage sequence is the part that would discriminate, and it is still open.
- **The mobile-element census is annotation keywords, not validated domain calls.** Counts include probable pseudogenes, which are abundant in this genus.
- **Homology search cannot find genuinely novel machinery**, which is what the hypothesis actually posits.
- **None of this is evidence for directed editing.** The census shows capacity. Capacity was never the missing step.

| Group | Genomes | With ≥ 1 defence system | With CRISPR-Cas |
| --- | ---: | ---: | ---: |
| *Wolbachia*, all assemblies | 492 | 70 (14.2%) | 0 |
| *Wolbachia*, complete genomes only | 332 | 54 (16.3%) | 0 |
| Anaplasmataceae, all genera | 623 | 76 (12.2%) | 0 |
| *Rickettsia*, complete genomes | 164 | 18 (11.0%) | 0 |
| Positive controls | 3 | 3 (100%) | 3 |

Full methods, caveats and per-genome calls are in [`analysis/anaplasmataceae-defence-survey/`](analysis/anaplasmataceae-defence-survey/).

## The primary prediction

Ordinary point mutation is strongly paternally biased: roughly 80% of new point mutations arise in the paternal germline. The hypothesis predicts that large, coordinated, functional innovations should run the other way and enter lineages through the **maternal** germline at above-chance rates. The reasoning is tractability, not intent. A small number of large, long-lived oocytes, in a body that symbionts routinely occupy, is a feasible target. A vast and continuously renewed sperm pool is not.

A maternal excess confined to coordinated innovations would run against the background trend rather than with it, which makes it hard to explain as an artefact of mutational opportunity.

**Status: untested.** No literature measuring parent of origin for major coordinated innovations could be located. The paper sets out the confounds (mitochondrial inheritance, regulatory evo-devo, ordinary maternal effects), five candidate study systems with the weakness of each, and the problem it cannot yet solve: parent of origin cannot be recovered for ancient fixed traits, so the test is restricted to recent or still-segregating adaptations.

## What would prove it wrong

1. Large coordinated innovations show no maternal excess in parent-of-origin tests across several independent systems, once the mitochondrial, regulatory and maternal-effect confounds are controlled.
2. Host germline mutation rate, spectrum and genomic distribution prove invariant between axenic and colonised animals in mutation-accumulation and trio designs.
3. Mining of vertically transmitted symbiont genomes finds no editing cassettes, or finds only phage-defence systems whose target specificity matches phage rather than host motifs.
4. No insertion anywhere matches the manufactured-sequence signature: no host paralogue ancestry, no close bacterial match, and no transposable-element hallmarks. This is the weakest of the five, because an argument from the absence of a database match is exactly the argument that failed for the tardigrade and human horizontal-transfer claims.
5. Candidate cassettes, where found, date to recent acquisitions in derived lineages rather than to the Proterozoic. This would falsify the Cambrian application while leaving the general mechanism open.

## The objections it has to survive

The paper lists seven and engages each rather than routing around them.

- **The blind watchmaker.** The appearance of coordinated design is an expected product of cumulative selection on undirected variation. No degree of apparent integration is evidence that anything directed it.
- **Evolution built this device and kept it out of the germline.** The RAG recombinase is a domesticated transposase that cuts and rejoins DNA, and it is confined to somatic cells.
- **The one bacterium with reliable germline access does not edit.** *Wolbachia*'s documented effects are reproductive manipulation, and its nuclear insertions are pseudogenised and silent.
- **Microbe-free lineages are not evolutionarily impaired.** Caterpillars have no resident gut microbiome, and Lepidoptera is the second most diverse insect order.
- **The information problem is only half-solved.** Positional bias produces faster search, not favourable mutation. That is a smaller claim than the hypothesis began with.
- **The lag problem is unmodelled.** The benefit of an edit reaches the editing lineage only after host generations have elapsed, and no model of that dilution exists.
- **Parsimony.** Standing variation, recombination and developmental architecture already account for the traced cases of rapid complex adaptation.

## Tests still to run

Four of the paper's secondary tests need only public genomes, and the paper's decision rule is to run them first.

| Test | Needs | State |
| --- | --- | --- |
| Symbiont targeting-module survey | Public genomes | **Partly run here.** DGR and bridge-recombinase searches and guide-complementarity scoring remain |
| Insertion-location comparison against a transposable-element baseline | Public genomes | Not run |
| Comparative phylogenetics of symbiont-bearing against symbiont-free clades | Public genomes | Not run |
| Dating of any targeting module found | Public genomes | Blocked on the first test |
| Mutation-accumulation lines: axenic, gnotobiotic, conventional | *Drosophila* or *C. elegans* bench work | Not run |
| Parent-offspring trio sequencing, axenic against conventional | Bench work, long-read sequencing | Not run |
| Plant against animal asymmetry | Bench work | Not run |

If you work on symbiont genomics or germline mutation and can run one of these, or can show why one cannot work, please [open an issue](https://github.com/rdleonhard/papers/issues).

## Reproduce the survey

```bash
pip install mdmparis-defense-finder matplotlib pandas
defense-finder update
cd analysis/anaplasmataceae-defence-survey
python3 scripts/dl.py          # fetch the 790 pinned proteomes from NCBI
./scripts/sweep.sh             # DefenseFinder sweep, about 1h45m on four cores
python3 scripts/aggregate.py   # per-genome calls -> results_per_genome.tsv
python3 scripts/tables.py      # mobile-element census and cas3 hit tables
python3 scripts/figures.py     # the figures above, light and dark
```

Requires Python 3.11+ and HMMER 3.4. `accessions.txt` and `targets.json` pin the exact 790 assemblies, so the set is reproducible as RefSeq grows. The figures are drawn only from the committed tables, so the last step runs on its own.

## What is in this repository

```
evolutionary_mechanism.md                  the paper, 12 sections and references
analysis/anaplasmataceae-defence-survey/
    README.md                              methods, caveats, composition of the 790
    SURVEY_SUMMARY.txt                     every headline number
    results_per_genome.tsv                 defence-system calls, one row per genome
    mobile_per_genome.tsv                  mobile-element census, one row per genome
    cas3_hits.tsv                          every raw cas3 profile hit, with E-values
    accessions.txt, targets.json           the pinned assembly set
    scripts/                               download, sweep, aggregate, probe, figures
docs/index.html                            the interactive companion, one file, no dependencies
figures/                                   README figures, light and dark
media/                                     explainer preview and share card
CITATION.cff                               citation metadata
```

## How this was made

The hypothesis, the argument and every editorial decision are the author's. The genome survey, the citation audit and the figures were built with Claude (Anthropic) working as a research and coding assistant under the author's direction, which is why it appears in the commit history. The correction described above came from the author challenging the assistant's first reading of its own result. Every citation that had been flagged as unverified was pinned to a primary source, and claims that could not be verified were removed rather than softened.

## Cite

> Leonhard, R. D. (2026). *Complex Life as Constructed Substrate: A testable hypothesis of prokaryotic genome engineering and the Cambrian radiation.* Working paper, revised 13 December 2026. https://github.com/rdleonhard/papers

GitHub's "Cite this repository" button reads the same details from [`CITATION.cff`](CITATION.cff).

## Author

**Robert Donald Leonhard, J.D., LL.M.**

- LL.M., Energy and Sustainable Development Law, West Virginia University College of Law
- J.D., University of Pittsburgh School of Law

This paper is independent research.

[Profile](https://rdleonhard.github.io/rob_profile/) · [GitHub](https://github.com/rdleonhard)
