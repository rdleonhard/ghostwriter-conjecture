# What needs testing

The [Ghostwriter conjecture](README.md) is untested, and its author cannot test it. This page breaks it into fourteen hypotheses that can each be tested on their own, and says for each one what to do, what result would count against it, and what it takes.

**Start with [H1](#h1-one-alphaproteobacterium-in-a-healthy-hippocampus).** It is the author's headline prediction, the most specific claim the conjecture makes, and it can be run on tissue that already exists. [H14](#h14-the-threshold-needs-a-partner) remains the test of the conjecture's central claim.

**Anyone who goes looking for a living engineer is bound by [ETHICS.md](ETHICS.md)**, the standing rules for how it is to be handled. They were written before anybody went looking.

If you can run one of these, or can show why one cannot work, please [open an issue](https://github.com/rdleonhard/ghostwriter-conjecture/issues/new/choose).

## How to read this page

- **Conjecture** means the whole proposal. It is a claim we think is worth testing and have no means to test.
- **Hypothesis** means one piece of it, stated so that a specific result would count against it.
- No hypothesis below has been confirmed. Where part of a test has been run, the result is given, including when it went against us.
- **The numbering changed on 26 December 2026.** The hippocampus prediction was promoted from H14 to H1, and everything from H1 to H13 moved up by one. The mother's side is now H2; the threshold is now H14.
- Section numbers point to [the paper](evolutionary_mechanism.md), which calls the conjecture "the hypothesis" throughout because it was written before this page.

## At a glance

| | Hypothesis | Needs | State |
| --- | --- | --- | --- |
| **[H1](#h1-one-alphaproteobacterium-in-a-healthy-hippocampus)** | **Exactly one living alphaproteobacterium sits in the hippocampus of a healthy mammal, in the same place in every individual** | Post-mortem tissue, in situ hybridisation and electron microscopy | **Not run. The author's headline prediction, and the place to start** |
| [H2](#h2-the-mothers-side) | Non-templated insertions show a maternal excess, against the paternal excess in point mutations | Public trio data; then a breeding colony | Untested. The cheap version can run on released data |
| [H3](#h3-the-phage-is-a-library) | The phage carried by *Wolbachia* accumulates sequence from its host lineage | Public genomes | Not run. The same architecture is documented in another symbiont |
| [H4](#h4-a-recording-enzyme) | Some *Wolbachia* reverse transcriptases are the kind that write DNA at a chosen site | Public genomes, purpose-built search profiles | Partly run. Retron search negative; the rest open |
| [H5](#h5-aimed-at-the-host) | Symbiont targeting machinery is matched to host sequence, not phage sequence | Public genomes; binding assays | Partly run. No CRISPR-Cas to score; other families open |
| [H6](#h6-a-template-at-the-cut) | Breaks made by symbiont nucleases in the host germline are sometimes repaired from a template | *Drosophila* bench work, sequencing | Not run |
| [H7](#h7-where-insertions-land) | Symbiont-derived insertions favour maternally inherited chromosomes beyond the usual bias | Public genomes | Not run |
| [H8](#h8-germline-mutation-depends-on-microbes) | Host germline mutation differs between germ-free and colonised animals | Germ-free animal facility, sequencing | Not run. Never measured by anyone, as far as we can find |
| [H9](#h9-symbiont-bearing-lineages-evolve-faster) | Lineages with ancient inherited symbionts show faster adaptive evolution | Public genomes | Not run |
| [H10](#h10-old-enough-for-the-cambrian) | Any machinery found predates the Cambrian | Public genomes | Blocked until H4 or H5 finds something |
| [H11](#h11-the-phage-travels-between-specialists) | Phage WO or its relatives occur in inherited symbionts other than *Wolbachia* that share a host | Public genomes | Not run |
| [H12](#h12-voltage-instead-of-sequence) | A symbiont changes host development by altering bioelectric state rather than by writing DNA | Voltage imaging, colonised and uncolonised animals | Partly run. *Wolbachia* ion-channel scan negative |
| [H13](#h13-the-courier-reaches-the-gonad) | Phage particles cross epithelial barriers and reach gonadal tissue without the bacterium | Cell culture; then an animal facility | Not run. Transcytosis is documented for five other tissues |
| [H14](#h14-the-threshold-needs-a-partner) | A body of many eukaryotic cells does not gain a new adaptation of the whole without a prokaryotic partner | Culture collections, sequencing; then long-term axenic culture | Not run. **Tests the conjecture's central claim** |

The paper's own decision rule (section 10.3): run the tests that need only public data first. If all of them come back negative, the expensive bench work is hard to justify. If any comes back positive, it becomes urgent.

---

## H1. One alphaproteobacterium in a healthy hippocampus

> **The author's headline prediction, staked 24 December 2026 and sharpened 26 December.** *In his words, 26 December:* "The strongest prediction is that there is exactly 1 a-Proteobacteria inside a healthy Hippocampus. That is the queen, that is the ghost. If we find exactly 1 in every healthy hippocampus, we've won."
>
> *And on 24 December:* "I'm going to boldly predict that we'll find a single bacterium in the hippocampus. I don't care how we check, as long as it's accurate." He stakes it deliberately: "I'm sticking to my guns on this prediction especially because it's not in the literature." The background exchange is in the journal entry [The courier and the cocoon](journal/2026-12-24-the-courier-and-the-cocoon.md).
>
> **This is the hypothesis to start with, and it is first on this page for that reason.** It is not the test of the conjecture's central claim — that is [H14](#h14-the-threshold-needs-a-partner), which asks whether a body needs a prokaryote at all. H1 asks something narrower and far more specific: whether the engineer can be found, counted and photographed at a named address in a healthy animal. It is the most falsifiable claim the conjecture makes, it runs against the standing expectation of the field, and it can be run on tissue that already exists.

**Claim.** The hippocampus of a healthy adult mammal contains **exactly one** living organism that is not the host, that organism belongs to the **Alphaproteobacteria**, and it sits in the **same anatomical position in individual after individual**. At most a small number of remnants of previous occupants may be present with it.

**Three things are predicted at once, and each can fail on its own.**

| | Prediction | Fails if |
| --- | --- | --- |
| **(a) Count** | Exactly one, per hippocampus, in healthy tissue | None found to the agreed standard; or a variable number, scattered, as contamination behaves |
| **(b) Clade** | Alphaproteobacteria | The occupant is real but belongs to another group |
| **(c) Position** | The same subfield and the same position across donors | Occupants are real but land at random, which is what handling artefact looks like |

Scored separately because they carry different weight. **(a) and (c) together are the result.** A fixed count at a fixed address is the thing contamination cannot imitate. **(b) is the author's sharpest commitment and the one most likely to cost him**: naming the clade in advance converts "we found a bacterium" into a prediction that a named group of organisms will be the one found. If an occupant is found at a fixed position and a fixed count but is not an alphaproteobacterium, (b) has failed and should be recorded as a failure — while remaining, on its own, a finding of the first order.

**Why alphaproteobacteria, and why one.**

*On the clade.* The conjecture's engineer is an inherited, intracellular prokaryote that has lived inside eukaryotic cells since before animals. The known organisms of that description cluster in one group. The mitochondrion itself descends from that branch ([Yang et al. 1985](https://doi.org/10.1073/pnas.82.13.4443)), as do *Rickettsia*, *Wolbachia* and the other inherited symbionts the conjecture has leaned on throughout, which is also why the repository's [790-genome survey](README.md#what-we-could-check-ourselves-a-790-genome-survey) searched those families and no others. The prediction is that the engineer is a relative of the passengers we already know about, not a stranger. *Note, for honesty's sake: because the mitochondrion is itself of alphaproteobacterial descent, a sequencing-based read-out cannot cleanly separate "an alphaproteobacterial occupant" from "the host's own mitochondria." This is the main reason the test below is an imaging test and the clade call is made on a separate, targeted probe rather than on bulk sequence.*

*On the number.* *In the author's words:* "The reason I think it's one is for the same reason there only should be one queen ant: to prevent rivals from fighting." The conjecture gives the engineer a reproductive monopoly over the body it occupies. Two of them in one chamber are competitors, and the arrangement that survives is the one that admits a single reproductive individual. The count is derived from the claim and is not an incidental detail of it.

*On the address.* The author's prediction of 22 December, recorded in paper section 8: "that thing built himself a walnut-sized command center inside a biological ship."

**The healthy–diseased contrast.** *The author's expectation, 26 December, recorded as his and **not checked against the literature** at his direction:* diseased hippocampal tissue should carry a **stronger** alphaproteobacterial signal than healthy tissue, because the discipline that holds the colony to one queen has broken down and there are several. Healthy tissue should carry a **small but non-zero** signal — small because there is one organism, non-zero because every healthy individual should have had one.

Two cautions are recorded with it, both Claude's:

- **The diseased arm may be retrodiction.** If a raised alphaproteobacterial signal in diseased brain is already published, that half of this hypothesis describes a known result rather than predicting an unknown one, and a referee will say so immediately. **Anyone taking this on should check that literature first and label the diseased arm accordingly.** The prediction that is unambiguously the author's, and unambiguously untested, is the healthy one: a small, consistent, position-fixed occupant where the field expects nothing at all.
- **Direction is cheaper than counts.** A difference *between two groups* survives contamination arguments that an absolute count cannot, because contamination should not know which block came from a diseased donor. If the healthy-tissue imaging proves too demanding to run first, the healthy-versus-diseased contrast is the more tractable entry point — but it is the weaker claim, and it is not what the author has staked.

**Why the existing negative results do not reach it.** The published work on bacteria in the healthy brain measures a population. Total bacterial biomass is quantified, and the signal is resolved into exogenous contamination and false-positive amplification of the host's own DNA ([Bedarf et al. 2021](https://doi.org/10.1186/s40168-021-01012-1)). A single cell in a whole hippocampus falls below the detection limit of those methods, and were its sequence to appear it would be indistinguishable from a reagent trace. Two further gaps stand: almost nobody has sampled the hippocampus specifically, and neither *Rickettsia* nor *Wolbachia* appears on the published list of reagent contaminants. The standing negative in paper section 8 was never capable of excluding one organism. **This hypothesis exists because nobody has looked for one.**

**The two signatures that separate an occupant from a contaminant.** These do the work that sterility controls cannot do at a count of one.

- **Fixed count.** Contamination arrives at random and scatters across a range of counts between samples. One resident predicts one, donor after donor.
- **Fixed position.** A contaminant lands where the handling put it: on cut surfaces, at random depths, in no particular subfield. A resident sits in the same place in every individual.

**The test.** Imaging, not sequencing. Sequencing cannot distinguish one occupant from one contaminant, and because the suspect clade is the mitochondrion's own, it cannot cleanly distinguish an occupant from the host either. It should not be the primary read-out.

1. **Fix the prediction in writing before any tissue is examined.** The subfield, by name, not "the hippocampus" as a whole. What counts as the organism: size range, membrane, visible ribosomes, nucleoid, division figures. What counts as a remnant. How the clade call is made. How many donors, and the stopping rule. Post it publicly before you look.
2. **Narrow the search volume.** A human hippocampus is several cubic centimetres and cannot be searched exhaustively at electron-microscope resolution. The prediction must name where to look, which is what makes the naming step scientific rather than procedural.
3. **Screen by in situ hybridisation** on serial sections with a universal bacterial ribosomal RNA probe, run alongside a nonsense probe of the same chemistry on adjacent sections.
4. **Call the clade on a separate, targeted probe** — an alphaproteobacterial probe scored against probes for other groups, on the same material — rather than on bulk sequence, for the mitochondrial reason given above.
5. **Confirm by electron microscopy** at any location the screen marks, looking for the features fixed in step 1.
6. **Carry controls through the whole procedure**: blocks from other brain regions and from non-neural tissue of the same donors, handled identically, plus reagent blanks.
7. **Score the three predictions separately**: count per hippocampus across donors; whether positions correspond between donors; and the clade call. Then, if the material allows, the healthy-versus-diseased contrast as a secondary analysis, with the literature check from above already on the record.

**The cheap pilot, which already exists in this repository.** Run the same question in *Drosophila paulistorum*, where the brain structures have been imaged by electron microscopy and the symbiont is obligatory. Ask of existing or new images whether one bacterium inside a brain bacteriocyte is distinguished from the rest by size, shape or position. That is test C in the README, and it is the same prediction in a system where a whole brain can actually be searched. **See [ETHICS.md](ETHICS.md) on the fly pilot: it is one of the three cases the standing rules have not resolved.**

**Counts against it.** Hippocampi examined to the agreed standard, in the agreed number, with no organism found; or organisms found at the same rate and in random positions in the control tissue carried through beside them. For the clade prediction specifically: an occupant that is consistently present and consistently placed but is not an alphaproteobacterium. The author has accepted that there is no partial result to retreat to on the count.

**Counts for neither side.** A sequencing hit with no image. Organisms found in variable numbers and scattered positions, which is what contamination looks like. Material from a donor with sepsis, meningitis or agonal infection.

**A positive result would not show** authorship. One resident alphaproteobacterium in the hippocampus of healthy donor after healthy donor would establish an occupant at a predicted address, in a predicted number, from a predicted group — and leave entirely open whether it writes anything, which is the question of [H4](#h4-a-recording-enzyme), [H5](#h5-aimed-at-the-host) and [H6](#h6-a-template-at-the-cut). The author's "we've won" should be read as a claim about the conjecture's predictive power rather than about its mechanism: a specific, public, prior prediction of a thing the field does not expect, confirmed, is the strongest possible argument that the conjecture is worth taking seriously. It is not by itself a demonstration that the engineer edits anything.

**Ethics.** Any work under this hypothesis is bound by [ETHICS.md](ETHICS.md), which was written before anybody went looking and is not optional. The short form: preserve and sustain, no procedure whose purpose is harm, nothing done to the reproductive line, and a named person on the review board whose only duty is to the organism.

**Needs.** Rapid-autopsy post-mortem brain tissue with ethical approval and donor consent naming this search, a neuropathology unit, fluorescence in situ hybridisation and electron microscopy. The fly pilot needs only existing images and someone who can read them. Promoted to H1 on 26 December 2026 at the author's instruction, having been added as H14 on 24 December. Paper section 8.

---

## H2. The mother's side

**Claim.** Two classes of heritable change split by parent in *opposite* directions. Insertions of sequence with no local homologous template — and especially insertions of sequence that does not look host-derived — show a maternal excess, against the documented paternal excess in single-nucleotide mutations.

This is a contrast test, not a claim that "mutation is maternal." Stated as a contrast it is harder to explain away, because an artefact of sequencing, phasing or parental age would have to push the two classes in opposite directions at once.

**Why it follows.** Ordinary point mutations are strongly paternal: roughly 80% of new ones arise in the father's germline. A bacterium living in the egg has a small number of large, long-lived cells to work on, where sperm are vast in number and constantly renewed. So if anything is editing, its fingerprints should be maternal, on exactly the class of events the conjecture is about, against a background that runs the other way. The conjecture does not predict a uniform maternal shift; it predicts a *split*, and the split is the signature.

**The test, cheap version — public trio data.** The parent-of-origin question can be asked today on data already released. deCODE assigned parent of origin to 42,961 de novo mutations in Icelandic trios ([Jónsson et al. 2017](https://doi.org/10.1038/sdata.2017.115)), and the follow-up work dates a fraction of maternal mutations to fetal oocytes before sister chromatid formation ([Arnadottir et al. 2025](https://doi.org/10.1038/s41586-025-09031-w)). Partition the parent-of-origin-assigned events by class — single-nucleotide substitutions against non-templated insertions — and test whether the maternal share differs between classes. The paternal excess in substitutions is the internal control: if it does not reproduce, the pipeline is broken and the insertion result means nothing.

This version tests the *split*, not the conjecture. Humans acquire no coordinated innovations in a pedigree, so a positive result here would establish only that a parent-of-origin asymmetry in insertions exists and is worth explaining. That is still the cheapest informative thing anyone could do with this conjecture.

**The cheap version, run.** *22 December 2026. Run by Claude at the author's request; the write-up and code are in [analysis/mothers-side](analysis/mothers-side/).* The predicted split was not found. In the table published with Jónsson et al. (2017), the mother's share of substitutions is 20.6% (8,630 of 41,899), which reproduces the known paternal excess. Her share of insertions is 17.1% (49 of 286), within chance of the same figure. Among insertions that are not a copy of the sequence beside them, 3 of 39 came from the mother. That leans against the claim, on too few events for Claude to treat it as a finding. The test is weak: the largest insertion in the file adds 28 bases, most add one, short-read sequencing cannot detect a long insert, and nothing so short can be scored as foreign. As stated above before the run, this version tests the split and not the conjecture. The full version has not been run.

**The long-read check, 23 December 2026, and it went the same way.** *Searched and tabulated by Claude at the author's direction. Short reads detect long insertions badly, so the obvious objection to the 22 December result was that the instrument, not the biology, produced it. It does not appear to be the instrument.*

- **The best long-read pedigree in the world now exists and points paternal.** Four generations of CEPH 1463, 28 members, five sequencing technologies, over 95% of each diploid genome phased and assembled: 41 validated de novo structural variants across eight transmissions, of which 16 are insertions, and 68% of all de novo structural variants are paternal ([Porubsky et al. 2025](https://doi.org/10.1038/s41586-025-08922-2)). Among the euchromatic de novo insertions the split is 8 paternal to 2 maternal, with 2 undetermined; among the non-tandem-repeat de novo insertions, 10 paternal to 4 maternal with 7 undetermined.
- **The detection gap closed and the ceiling did not move.** Long reads found 24 de novo structural variants where short reads found 1 in the same trios ([Kucuk et al. 2023](https://doi.org/10.1186/s13073-023-01183-6)). But the largest non-tandem-repeat de novo insertion in the whole platinum pedigree is **27 bases**, against the 28-base ceiling the short-read Icelandic data gave. Above that size every de novo insertion they found is either a tandem-repeat expansion or one mobile element.
- **The one large non-repeat insertion is maternal, and its template was found.** A single full-length 3,407-base SVA retrotransposition is the only non-tandem-repeat structural insertion in the study. It came through the mother. The authors located its donor about 23 megabases upstream on the same maternal haplotype ([Porubsky et al. 2025](https://doi.org/10.1038/s41586-025-08922-2)). One event proves nothing either way, and the template search found a template.
- **The largest short-read study will not answer the question at all.** Of 865 germline de novo structural variants in 4,735 offspring, the phased ones are 66% to 74% paternal, but the authors state that they did not analyse parent of origin for insertion variants, and in their public callset every one of the 165 insertion rows is unphased ([Belyeu et al. 2021](https://doi.org/10.1016/j.ajhg.2021.02.012)). They do report 12 insertions belonging to no mobile-element family, 1 to 45 bases except for one 6,895-base outlier, but the inserted sequence is not resolved and no homology search was run, so "no family assigned" is not "no template anywhere".
- **Other species point the same way.** In 127 three-generation cattle pedigrees, de novo structural variants preferentially affect the paternal genome ([Lee et al. 2023](https://doi.org/10.1101/gr.277884.123)). In 390 dog trios the paternal age effect is about 1.5 times the human one, though the authors also report a maternal mechanism of germline instability mediated by *MLH1* ([Zhang et al. 2025](https://doi.org/10.1186/s13059-025-03804-2)). Neither publishes a de novo insertion catalogue with parent of origin, and no long-read one exists in any non-human species.
- **A warning for anyone who runs this next.** Long-read calls of small de novo insertions validate badly: of ten long-read-unique small insertions tested in one study, none was confirmed as a true de novo event, about 70% being inherited after all, while 11 of 13 substitutions were confirmed ([Kucuk et al. 2023](https://doi.org/10.1186/s13073-023-01183-6)). Any apparent non-templated insertion signal needs orthogonal validation before it means anything.

**What the check leaves standing, and it is the sharpest thing in this hypothesis.** *Claude's note at the author's direction.* The prediction has still not been tested as written, and the reason is specific: **nobody has ever searched the genome for a template.** Across every study above, de novo insertions are classified by whether they match a known mobile element, not by whether their sequence exists anywhere else in that individual's genome. The one donor search ever performed was run on one insertion and found the donor. The distinctive signature this conjecture predicts, an insertion whose sequence has no source in the host genome at all, has therefore never been looked for, in any species, by anyone. The pieces to look are all demonstrated at n = 8 in [Porubsky et al. 2025](https://doi.org/10.1038/s41586-025-08922-2): assembly-based calling, 96% phasing, and donor mapping. What is missing is scale and the question. That is a gap worth naming in public, and it is what H2 should now ask for: a long-read trio cohort in the hundreds to thousands of transmissions, with phased, sequence-resolved de novo insertions and a systematic genome-wide donor search, pre-registered.

Two cautions belong with that. The open part of the platinum pedigree covers 23 of 28 members, and the member carrying the maternal SVA is in the controlled part (dbGaP phs003793.v1.p1), though the de novo table itself is openly published and was tabulated for this note. And the directional evidence available today runs against the conjecture twice over, in the Icelandic short-read data on 22 December and in the platinum pedigree on 23 December. Neither is anywhere near enough data to settle it, and neither is the conjecture's own test.

**The test, full version.** Reciprocal crosses with parent-offspring trio sequencing in a population that is acquiring a coordinated innovation now, scoring each event for which parent it came through. The class of event must be defined before looking at the data. The paper's definition (section 1): a heritable change that needs coordinated alteration at multiple unlinked loci, produces a structure or capability the parents lacked, and cannot be produced by shifting the frequency of variants already present.

**Counts against it.** The two classes split the same way, or not at all, across several independent systems once the confounds below are controlled. A maternal excess in *both* classes counts against it too: that is a maternal-effect artefact, not a signature.

**A positive result would not show** that bacteria did it. Three ordinary explanations must be excluded first: mitochondria are inherited from the mother; mothers shape offspring through provisioning without changing their DNA; and regulatory changes to existing genes build new structures with no editor involved.

**The mammal problem.** Mammals are the group with pedigrees and public trio data, which is why the cheap version is available at all. They are also the worst group for interpreting a positive result. In an insect the symbiont can be cleared and everything else maternal left intact; in a mammal, mitochondria, egg cytoplasm, placental environment, milk and maternal care all load onto the same parent and cannot be separated. A maternal excess in a mammal tells you a maternal effect exists, and nothing about which one. Treat the human trio result as a reason to look further, never as support.

**How much data.** The [interactive calculator](https://rdleonhard.github.io/ghostwriter-conjecture/#model-2) sizes the study. As an illustration, if the true maternal share were 45% against a 20% baseline, about 24 scored events would give 80% power at the 5% level. Both shares are assumptions. The 20% is borrowed from point mutations, because no baseline has been measured for this class of event.

**The hard part.** Parent of origin cannot be recovered for ancient fixed traits. There is no cross to trace for a turtle shell or a Cambrian body plan. The test is confined to recent or still-segregating changes, which excludes every case that motivated the conjecture. The paper lists five candidate systems (stickleback, cichlids, pedigreed dogs and livestock, cnidarians or planarians, plants with endophytes) and the weakness of each. None cleanly gives both a truly coordinated innovation and a traceable cross. **Finding one is the most useful thing a reader could contribute.**

**Needs.** A breeding colony, long-read trio sequencing, and a pre-registered scoring rule. Paper section 10.2.

## H3. The phage is a library

**Claim.** Phage WO, the virus carried in most *Wolbachia* genomes, accumulates sequence from the host lineage its *Wolbachia* lives in, and its contents change over time.

**The architecture is documented, in a different symbiont.** *Hamiltonella defensa* is an inherited bacterium of aphids. It carries a phage, APSE, whose cargo of eukaryote-targeting toxins is what protects the aphid from parasitoid wasps: aphids carrying the bacterium without the phage are significantly less protected. The cargo slot is swappable. Sequencing seven further APSE strains found the lysis region to be a hot spot for non-homologous recombination, with four new toxins from three families dropped into the same position, and the authors concluded that "phage may act as a conduit for ongoing gene exchange among heritable endosymbionts" ([Degnan & Moran 2008](https://doi.org/10.1128/AEM.01285-08)). A later comparison of 16 APSE genomes found repeated recombination between lineages and mobile elements feeding new genes into the cassette ([Rouïl et al. 2020](https://doi.org/10.1093/gbe/evaa089)).

So an inherited symbiont carrying a phage with a variable cargo slot, whose contents determine a host trait and are exchanged among heritable endosymbionts, is a real thing and not a conjecture. Three differences keep it from doing the conjecture's work: the cargo is toxins, it acts as a protein rather than editing the host genome, and it defends rather than builds.

**What is known about WO specifically.** Phage WO carries a module of genes with animal-like domains, found almost only in the phage and not on the bacterial chromosome. The commonest is a domain from black widow spider toxin. The authors who described it read the pattern as lateral transfer between phage and animal genomes ([Bordenstein & Bordenstein 2016](https://doi.org/10.1038/ncomms13155)). That establishes that animal-like sequence is in the phage. It does not establish where each piece came from, when, or that anything is being accumulated.

**Nothing has to know what the cargo does.** An earlier version of this conjecture supposed a sensor: something inside the bacterium that inspects genetic material and works out what it would build. No such thing exists in biology, and it would require a bacterium to run an animal's development forward in order to predict the result.

The APSE system shows the job being done without one. Recombination drops new cassettes into the slot blindly. Aphids whose cassette happens to defeat the wasp survive and pass on both bacterium and phage; the rest do not. After enough rounds the library holds cargo that works, and nothing ever inspected anything. The curation is done by consequence, across very many infections, not by inspection inside one cell. That is the version this conjecture adopts, and it is the same logic as the rest of the argument: a bias that paid off in the past, kept by selection, needing no foresight.

**The honest cost of that move.** Selection by consequence is slow and local. It accounts well for a toxin cassette, where one gene produces one effect within one generation. It accounts poorly for a large coordinated innovation, which is what the conjecture is actually about. That tension is unresolved, and it is the strongest internal objection to the collection step.

**The test.** For every animal-like domain in every sequenced phage WO, find its closest relatives and date its arrival. Then ask two questions. Do the sources track the host that strain actually lives in, or its recent ancestors? And does the module gain and lose content along the *Wolbachia* tree, as APSE's cassette does along its own, or was it acquired once long ago and carried unchanged?

**Counts against it.** The animal-like domains trace to one or a few ancient acquisitions unrelated to current hosts, with no turnover since.

**A positive result would not show** that anything is written back into a host. A phage that picks up host DNA is a phage that picks up host DNA. This hypothesis concerns collecting only.

**Needs.** Public genomes and phage WO expertise. Analysis only. Added to the conjecture 18 December 2026; not in the paper.

## H4. A recording enzyme

**Claim.** Some of the reverse transcriptases in *Wolbachia* belong to families that write new DNA from an RNA template at a chosen place, and are not all selfish elements copying themselves.

**Why it follows.** Making new sequence requires an enzyme that writes DNA. Reverse transcriptases do that, and two bacterial families (retrons and diversity-generating retroelements) do it in a controlled, site-specific way.

**What we found.** Reverse transcriptases are annotated in 437 of 492 *Wolbachia* genomes (89%), about 5.6 per genome, and in none of 114 *Anaplasma* and *Ehrlichia* genomes. Those are annotation keywords, not verified calls, and the type of each enzyme is unknown. The retron and defence-associated reverse transcriptase models in DefenseFinder were run across all 623 Anaplasmataceae genomes and assembled into no complete system in any of them. That part of the test went against the hypothesis.

**The test.** Classify every *Wolbachia* reverse transcriptase by family. Search specifically for diversity-generating retroelements, which DefenseFinder has no models for, and for bridge recombinases. Both need purpose-built profiles.

**Counts against it.** Every reverse transcriptase is a group II intron enzyme, a fragment, or a pseudogene.

**A positive result would not show** that the enzyme acts on host DNA. Every such system described so far acts on bacterial or phage DNA.

**Needs.** Public genomes. Analysis only. Paper sections 4 and 5; survey in [`analysis/anaplasmataceae-defence-survey/`](analysis/anaplasmataceae-defence-survey/).

## H5. Aimed at the host

**Claim.** Where symbionts carry machinery that recognises specific DNA sequence, its targets match host sequence and not phage or plasmid sequence.

**Why it follows.** An editor that places sequence at a chosen address must carry something that reads the address.

**What we found.** The obvious candidate is CRISPR-Cas, and *Wolbachia* has none. No complete CRISPR-Cas system was found in any of 623 Anaplasmataceae genomes or 164 *Rickettsia* genomes, while three control genomes returned theirs. So there are no CRISPR guides to score. This is not a general negative: retrons, diversity-generating retroelements and bridge recombinases all target without a CRISPR array, and a lineage that uses phage as a tool would be selected against carrying anti-phage immunity.

**The test.** Once H4 identifies candidate modules, score their guide or template sequences against host genomes and against phage and plasmid sequence. For protein-based readers, test binding to predicted host sites directly.

**Counts against it.** Targeting modules are absent, or their specificity matches phage and plasmid sequence only.

**A positive result would not show** that the target gets edited, only that it is recognised.

**Needs.** Public genomes for the scoring; a molecular biology lab for binding assays. Paper sections 5 and 10.3. See also conjecture 23 under [related work](#related-work-by-others).

## H6. A template at the cut

**Claim.** In a host germline colonised by *Wolbachia*, DNA breaks made by symbiont nucleases are sometimes repaired using a template, not only patched with errors.

**Why it follows.** Editing needs a cut and a template. The cut is documented: the *Wolbachia* protein CinB is a nuclease, it is delivered into the host germline, and it acts where paternal DNA is being repackaged ([Chen et al. 2019](https://doi.org/10.1073/pnas.1914571116)). What has been reported downstream of the cut is damage. Nothing has been seen supplying a template.

**The test.** Sequence the repair junctions in developing sperm cells of flies expressing the *cif* genes and in controls, and look for repairs that copy from a template.

**Counts against it.** Repair at these breaks is error-prone or absent in every case, as in ordinary DNA damage.

**A positive result would not show** that the template came from the bacterium, or that the outcome helps the host. It would move one rung (manufactured sequence, 2d in the paper) from unobserved to possible.

**Needs.** *Drosophila* genetics, germline dissection, long-read sequencing. Paper section 5. See also conjecture 37 under [related work](#related-work-by-others).

## H7. Where insertions land

**Claim.** Symbiont-derived DNA in host genomes falls on maternally inherited or female-biased chromosomes more often than transposable elements do in the same genomes.

**Why it follows.** An edit pays the bacterium only if it travels with the bacterium, which means down the maternal line.

**What is already known.** There are two hits and one clear miss. A *Wolbachia* insert became a female sex chromosome in the pillbug, and a fragment sits on the X of the adzuki bean beetle. The largest known insert, in *Drosophila ananassae*, is on chromosome 4. The hits are weaker than they look: X and W chromosomes collect inserted material of every kind, and the beetle insert is dead.

**The test.** Compare the chromosomal distribution of symbiont-derived insertions with that of transposable elements genome by genome. The transposable-element baseline absorbs the general tendency of sex chromosomes to collect junk, which is why it is required and not optional.

**Counts against it.** No enrichment over the transposable-element baseline.

**A positive result would not show** direction. It would show a bias in where symbiont DNA ends up or survives.

**Needs.** Public genomes. Analysis only. Paper section 5.

## H8. Germline mutation depends on microbes

**Claim.** The rate, type or genomic location of new heritable mutations in an animal differs depending on whether it carries its microbes.

**Why it follows.** If microbes contribute anything to the heritable genome, removing them should change what appears in it.

**What is already known.** As far as we can find, this has never been measured. There are germline mutation rates for many vertebrates and studies of microbial effects on mutations in body tissues, but no comparison of host germline mutation between germ-free and colonised animals.

**The test.** Mutation-accumulation lines: 50 single-pair lines per arm (germ-free, a defined community, conventional), 30 generations, whole-genome sequencing of founders and endpoints. Or parent-offspring trios, germ-free against conventional. Or the same design in a plant with and without its endophytes, where the conjecture predicts a larger effect because plants have no sealed-off germline. All host DNA must come from dissected gonads or surface-sterilised embryos, never whole animals.

**Counts against it.** Identical rate, identical spectrum, and uniform distribution across arms.

**A positive result would not show** direction. Germ-free animals differ from normal ones in immunity, gut and metabolism, so a difference has many possible causes. It would be a significant finding on its own, and it would still fall short.

**Needs.** A germ-free animal facility and sequencing. Paper section 10.3.

## H9. Symbiont-bearing lineages evolve faster

**Claim.** Arthropod groups with ancient, inherited symbionts show higher rates of adaptive molecular evolution and diversification than groups without.

**The test.** Comparative phylogenetics across clades with and without such symbionts, controlling for body size, generation time and effective population size.

**Counts against it.** No association once those are controlled.

**A positive result would not show** a mechanism. Symbionts open new diets and habitats, which speeds diversification for ordinary ecological reasons.

**Needs.** Public genomes. Analysis only. Paper section 10.3.

## H10. Old enough for the Cambrian

**Claim.** If H4 or H5 finds machinery, it dates to before the Cambrian (more than 541 million years ago) and is present in symbionts of early-branching animals.

**The test.** Phylogenetic dating of whatever is found, across symbiont lineages.

**Counts against it.** A recent origin confined to symbionts of derived insects. That would sink the Cambrian application of the conjecture while leaving the general mechanism open.

**Needs.** Public genomes. Blocked until H4 or H5 turns something up. Paper section 9.

## H11. The phage travels between specialists

**Claim.** Phage WO, or close relatives of it, occur in inherited symbionts other than *Wolbachia* that share a host: *Cardinium*, *Rickettsia*, *Spiroplasma* or others.

**Why it follows.** The conjecture may need more than one specialist. If the bacterium that collects material is not the bacterium with germline access, something has to carry material between them, and a phage is the obvious courier. This also loosens a constraint the conjecture has carried from the start, that one lineage must do everything.

**What is already known.** WO moves between *Wolbachia* strains co-infecting a single insect. That was verified in wild populations of field crickets and leaf beetles, with a conservative estimate of at least one transfer every 0 to 5.4 million years within a host species ([Chafee et al. 2010](https://doi.org/10.1093/molbev/msp275)). Because *Wolbachia* lives inside animal cells, a particle leaving one and entering another must cross host cytoplasm, which is the Bordensteins' own explanation for why WO carries animal-like genes. In the aphid system, APSE's conserved flanking genes cluster with phage sequences from two other heritable endosymbionts, so phage lineages do span symbiont species. Co-infection of one insect by *Wolbachia* alongside *Cardinium* or *Rickettsia* is common. What has not been documented is WO itself inside a non-*Wolbachia* symbiont.

**The test.** Search sequenced genomes and insect metagenomes of *Cardinium*, *Rickettsia*, *Spiroplasma*, *Arsenophonus* and other inherited symbionts for WO structural genes and for the eukaryotic association module. Where one host carries two symbionts, compare their phage content directly, and check whether shared sequence is better explained by traffic between them than by common ancestry.

**Counts against it.** WO and its close relatives are confined to *Wolbachia*, with nothing in co-occurring symbionts beyond what shared ancestry already explains.

**A positive result would not show** that anything is collected or delivered. A phage with a broad host range is a phage with a broad host range.

**Needs.** Public genomes. Analysis only. Added 18 December 2026; not in the paper.

## H12. Voltage instead of sequence

**Claim.** An inherited symbiont changes its host's development by altering bioelectric state rather than by writing DNA.

**Why it follows.** Large-scale anatomy appears to be specified partly by patterns of membrane voltage, not by sequence alone. In frog embryos, voltage and pH patterns appear across the ectoderm before the face forms, the hyperpolarised regions mark the folding tissue, and blocking the proton pump that produces those patterns deforms both the voltage map and the resulting face ([Vandenberg, Morrie & Adams 2011](https://doi.org/10.1002/dvdy.22685)). A broader programme argues that such a pattern can act as a stored target shape toward which tissue regenerates ([Levin, Pietak & Bischof 2019](https://doi.org/10.1016/j.semcdb.2018.04.003)).

If shape is partly bioelectric, a symbiont could change shape without touching the genome. That route needs no manufactured sequence, so it skips the step that has never been observed in any host, and it needs no foresight, because the pattern already encodes the target. This hypothesis is an alternative to step 3 of the conjecture, not a part of it. Its failure would not sink the conjecture, and its success would not establish the rest of it.

**What we found, and it was negative.** A keyword scan of annotated proteins across 376 *Wolbachia* proteomes finds the ordinary bacterial complement and nothing specialised. Present: one potassium transporter per genome, the same as in *Anaplasma* and *Ehrlichia*; ATP synthase in all 376; a sodium or proton antiporter at 2.7 per genome against about 1.0 in those relatives. Effectively absent: voltage-gated channels (0 of 376), mechanosensitive channels (0 of 376), calcium transporters (1 of 376), and the V-type proton ATPase (3 of 376), which is the pump whose blockade deforms the frog face. *Wolbachia* has a membrane voltage, as every bacterium must, and no apparatus for imposing one on anything else. These are annotation keywords rather than verified calls, and no other inherited symbiont has been scanned.

**The test.** In tissue colonised and uncolonised by an inherited symbiont, image membrane voltage during development with reporter dyes, and test whether removing the symbiont changes the pattern and the morphology that follows. The genome scan above should first be extended to symbionts other than *Wolbachia* to choose a candidate.

**Counts against it.** Colonised and uncolonised tissue show the same bioelectric patterns, or differences that do not change morphology.

**A positive result would not show heritability**, which is this route's weakest point. A voltage change alters an individual. For it to matter to the conjecture it has to persist into the next generation, and the claim that a bioelectric pattern can carry such a memory is contested.

**Needs.** Voltage imaging and an animal system that can be reared with and without its symbiont. The genome scan runs on public data. Added 18 December 2026; not in the paper.

## H13. The courier reaches the gonad

**Claim.** Phage particles released by a symbiont cross epithelial barriers into the body interior and reach gonadal tissue, without the bacterium going anywhere.

**Why it follows.** The conjecture's hardest physical obstacle has always been access: the editor has to reach the germline, and in most hosts it cannot. This hypothesis removes the requirement. If the phage is the library and the courier — which is the architecture adopted in [H3](#h3-the-phage-is-a-library) — then the bacterium can stay where it is and only the cargo has to travel. The symbiont needs to be in the host and heritable; it does not need to be in the egg.

**What is already known.** Phage transcytosis across epithelium is documented. Diverse phages cross confluent cell layers derived from gut, lung, liver, kidney and brain, with a significant directional preference for apical-to-basolateral transport, about 0.1% of applied phage moving over two hours and crossing within ten minutes, trafficking through the vesicular and cytosolic compartments ([Nguyen et al. 2017](https://doi.org/10.1128/mBio.01874-17)). Phages are recovered from blood, lymph and organs — compartments long treated as sterile. The authors extrapolate roughly 31 billion phage particles crossing the gut epithelium into the body each day.

**Gonadal tissue was not among the layers tested.** That is the gap this hypothesis names.

**The test.** Two stages, the first cheap.

1. Repeat the transcytosis assay with gonadal and germ-cell-derived cell layers, run alongside a gut layer as positive control and a no-cell filter as negative control, using phage WO or an APSE-type phage rather than the laboratory coliphages. Score transport rate and direction.
2. In an animal carrying a vertically transmitted symbiont, assay gonadal tissue for symbiont-derived phage sequence by qPCR and locate it by in situ hybridisation, against uncolonised or germ-free controls.

**Counts against it.** No transport across gonadal layers above the no-cell control while the gut layer transports normally. Or, in the animal, no phage signal in gonad above the uncolonised background. Either result closes the courier route and sends the conjecture back to needing the organism itself in the egg.

**A positive result would not show** anything about editing. A phage particle arriving in gonadal tissue is a very long way from sequence entering a germ cell's genome, and further still from that sequence doing something. It would establish delivery and nothing else. It also would not show targeting: the published transport is broad and non-specific across five unrelated tissue types, which is what passive absorption looks like. **Nothing here supports the idea that a phage carries instructions for where to go.** If anyone wants that claim, it needs its own hypothesis and its own test.

**Needs.** Cell culture for stage 1 — no new method, and the protocol is published. An animal facility with a colonised and an uncolonised line for stage 2. Added 18 December 2026; not in the paper.

## H14. The threshold needs a partner

> **Revised 20 December 2026.** H14 was first posted on 18 December on a different wording of the threshold. That version, and what became of it, is kept at the [end of this section](#h14-as-first-posted).

**Claim.** A body of many eukaryotic cells does not gain a new adaptation of the body as a whole without a prokaryotic partner. Kept sterile, such a lineage can go on using and rearranging what its genome already holds. It does not evolve something new at the level of the body.

**Why it follows.** This is the conjecture's central claim stated as something checkable. The reasoning is that a mutation arises in one cell and is selected for what it does for that cell, while the colony as a whole is an equilibrium that selects against variance. It is the only hypothesis here that tests the central claim rather than its mechanism.

**What is already known, on both sides.**

*For.* Two independent lineages show bacterially induced transitions toward multicellularity. In the choanoflagellate *Salpingoeca rosetta*, closest living relative of animals, rosette development is induced by a bacterial sulfonolipid at femtomolar potency ([Alegado et al. 2012](https://doi.org/10.7554/eLife.00013)). In *Chlamydomonas reinhardtii*, the unicellular relative of the volvocine algae, bacterial marginolactones induce multicellular gloeocapsoids whose matrix the authors suggest may be ancestral to that of *Volvox* ([Krespach et al. 2021](https://doi.org/10.1073/pnas.2100892118)). The genes behind *Volvox*'s body cells are found in relatives that have no body cells, and are estimated to be about 200 million years older than the trait ([Grochau-Wright et al. 2017](https://doi.org/10.1111/jeb.13100)). As far as we have found, nobody has watched a new division of labour arise from scratch in a sterile flask.

*Against.* Both induction cases are chemical signalling, not editing, so they say nothing about the authorship half. The volvocine transition is being explained by ordinary genetics with no prokaryote invoked ([Ferris et al. 2010](https://doi.org/10.1126/science.1186222)). *Volvox carteri* builds its body normally in sterile culture ([Kochert 1968](https://doi.org/10.1111/j.1550-7408.1968.tb02154.x)), so a body does not need bacteria present to make itself. The standard reply to the game-theory argument is that a body grown from one cell is a clone, with nothing for a selfish gene to defect from, and experiments support it ([Kuzdzal-Fick et al. 2011](https://doi.org/10.1126/science.1213272)). The author's answer to that reply is set out with the [colony model](analysis/colony-model/).

**The test.** Two stages.

1. **Survey.** Independent origins of multicellularity are the sample. There are upward of twenty, across algae, fungi, amoebozoa and animals, many with sequenced genomes and culturable representatives. For each, ask whether the lineage carries an obligate or near-obligate prokaryotic associate. Start with the volvocine series, already in culture collections: *Chlamydomonas*, *Gonium*, *Eudorina*, *Pleodorina*, *Volvox*. Sequence the associated bacterial community at each grade.
2. **Experiment.** Take a sterile lineage that already has a differentiated body. Axenic *Volvox carteri* is the obvious material. Keep it sterile and under sustained selection for a new trait of the body as a whole, beside the same lineage carrying its normal bacteria. Sequence the founders and the endpoints.

Three things have to be fixed before the experiment starts, or the result will be arguable whichever way it goes:

- **How long and how large.** Number of generations and population size.
- **How sterility is checked,** and how often, for the whole run.
- **What counts as new.** The causal change must be a mutation that arose during the experiment and is absent from the founder's genome. Sorting of variation already present does not count. Re-expression of a programme the lineage's ancestors already had does not count.

**Counts against it.** The sterile line evolves a new, heritable adaptation of the body as a whole, and the mutation behind it arose during the experiment. One clean case is enough.

**Counts for neither side.** Normal development in sterile culture. A sterile line losing a trait, or regaining an ancestral one. Adaptation by sorting variation the founders already carried. A sterile line that evolves nothing, unless the colonised line beside it does evolve something new under the same conditions.

**Known difficulties.** The time involved is geological and laboratory runs last hundreds of generations. Sterility has to be proven for years. And "not already written" is hard to rule on, because nearly all evolution reuses existing sequence, in bacteria as much as in bodies.

**A positive result would not show** authorship. A sterile line that stalls while its colonised twin innovates would establish that a prokaryote is required and leave entirely open whether it supplies a signal or a sequence. On the evidence so far, a signal is the more likely answer. The survey faces an ordering problem of its own: an associate found today may have arrived long after the transition, so the association has to be ancestral, not merely present.

**Needs.** Culture collections and 16S or shotgun sequencing for the survey, which is cheap and largely public. Long-term axenic culture and whole-genome sequencing for the experiment. Added 18 December 2026, revised 20 December 2026. Paper section 10.1.

### H14 as first posted

The 18 December version read:

> **Claim.** Eukaryotic lineages that crossed the threshold — from a mesh to an organised body with inherited division of labour, a maintained axis, or a germ–soma split — did so in the presence of a prokaryotic partner, and did not cross it without one.
>
> **Counts against it.** A lineage above the threshold that develops normally when axenic, through a full life cycle including the differentiation that puts it above the line. Axenic *Volvox* producing normal somatic and germ cells would do it on its own. This would falsify the necessity half of the conjecture, and the conjecture should be recorded as failed rather than the threshold redrawn.

**What happened.** Within a day it was established that *Volvox carteri* has been kept in sterile culture since the 1960s and builds its two cell types normally there ([Kochert 1968](https://doi.org/10.1111/j.1550-7408.1968.tb02154.x)). On the wording above, the "counts against" condition is met.

**Claude's reading.** On the 18 December wording, the necessity half failed this test.

**Leonhard's position.** The 18 December wording was the assistant's and misstated his claim. The claim has been the same since at least August 2026, and it is about evolving a body, not about building one from genes already present. Sterile *Volvox* shows development without bacteria. It does not show a sterile body gaining anything new.

The first version is kept here so that a reader can judge the revision for themselves.

---

## What would sink the conjecture

Taken from section 12 of the paper.

1. [H1](#h1-one-alphaproteobacterium-in-a-healthy-hippocampus) fails: hippocampi are examined to the agreed standard and no resident organism is found. The author's headline prediction, staked 24 December 2026. This sinks his account of where the engineer sits in a mammal, and with it the human application. It does not reach the necessity claim, which is H14's business.
2. H14 fails: a body of many eukaryotic cells, kept free of prokaryotes, evolves a new adaptation of the whole from a mutation that arose while it was sterile. This sinks the necessity half, and with it the conjecture's central claim. (Revised 20 December 2026; the first wording is kept under [H14](#h14-as-first-posted).)
3. H2 fails: the two classes of change do not split by parent in opposite directions, across several independent systems with the confounds controlled.
4. H8 fails: host germline mutation is the same with and without microbes.
5. H4 and H5 fail: inherited symbionts carry no editing machinery, or only phage defence aimed at phage.
6. No insertion anywhere looks manufactured: no host ancestry, no close bacterial match, no transposable-element hallmarks. This is the weakest of the five, because "no match in the database" is the same argument that failed for earlier claims of gene transfer into tardigrades and humans.
7. H10 fails. This sinks the Cambrian application only.
8. Cod are shown to have no bacteria that pass from mother to offspring. The author's own stake, added 20 December 2026: the cod antifreeze gene was built from the fish's own non-coding DNA, and the conjecture allows a new gene only two sources, another animal or bacteria. Not yet written up as a hypothesis. Paper section 11.
9. A host is shown to have evolved an adaptation that rids it of its editor, the editor having been named beforehand as the bacterium it passes on with the egg. Also the author's stake, added 20 December 2026. Paper section 7.

## Related work by others

On 17 December 2026 Anthropic published [Claude Conjectures](https://conjectures.claude.com/), a catalog of candidate discoveries produced by AI agents searching public genomic data. Three entries bear on this conjecture. They are independent of this project, they are untested, and their authors list their own limitations.

| Catalog entry | What it proposes | Bears on |
| --- | --- | --- |
| [37](https://conjectures.claude.com/genome-gazing/37) | *Wolbachia* proteins resembling TALE DNA-binding proteins may cause targeted, heritable C-to-T changes in insect ribosomal RNA genes | H6: a symbiont changing host germline sequence at chosen sites |
| [23](https://conjectures.claude.com/genome-gazing/23) | Repeat proteins of *Wolbachia* and insects may recognise insect ribosomal RNA genes one base per repeat | H5: a symbiont protein that reads host sequence |
| [131](https://conjectures.claude.com/genome-gazing/131) | Some bacteria of the mouth and nose may take CRISPR spacers from the chromosomes of their animal host | H5, in reverse: host sequence stored in a bacterial targeting array |

What to keep in mind:

- **Entry 37 reports its own failed check.** Across species, insects whose *Wolbachia* carries a given gene type show the matching change in 132 of 139 cases, against 6 of 91 in infected relatives without it. Within five species, carriers and non-carriers barely differ (0.96 to 1.54 times, where at least 5 times was expected). Its authors note the changes could be old variants inherited along with *Wolbachia*.
- **Even if all three hold, they do not establish this conjecture.** Entry 37 concerns single-letter changes in one gene family. It says nothing about manufactured sequence, coordinated innovation, or benefit to the host.
- **Our survey could not have found these proteins.** TALE-like repeat proteins are in neither DefenseFinder nor our annotation census.

Anthropic is funding academic and nonprofit laboratories to test catalog entries. A laboratory testing entry 37 could add one readout at little extra cost: whether the changes arise on the maternally inherited copy. That would be the first direct measurement bearing on H2, for single-letter edits if not for coordinated innovations. A laboratory already sequencing co-infected insects could also settle H11 from the same data. If you are that laboratory, we would like to hear from you.

## Taking one on

1. [Open an issue](https://github.com/rdleonhard/ghostwriter-conjecture/issues/new/choose) saying which hypothesis, what you would do, and what you would need.
2. Fix your scoring rule before you look at the data, and post it. A test whose pass mark is set afterwards can absorb any result.
3. Publish what you find wherever you choose. The work and the credit are yours.

Results that go against the conjecture will be recorded on the front page of this repository with the same prominence as results that go for it. One already is.
