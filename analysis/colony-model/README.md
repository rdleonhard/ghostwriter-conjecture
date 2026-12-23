# A model of the sterile colony

**Leonhard's conjecture says a colony of eukaryotic cells cannot evolve a new body-level adaptation on its own. This model asks what a simulated colony with no microbes does.**

[The conjecture](../../README.md) holds that complex life is a substrate shaped by prokaryotes, and that a mesh of eukaryotic cells left to itself stays a mesh. The test it asks for is a bacteria-free line, watched for a new adaptation. This is a computer model of that test, written and run on 19 December 2026 with the settings committed here.

The page is laid out the way the work went: where the model agrees with the conjecture, Claude's pushback, and Leonhard's reply. **The conjecture is untested. This model neither proves it nor disproves it,** and the disagreement below is left open.

> **This is a model, not evidence.** A model shows what follows from its assumptions. It cannot show that the assumptions hold in a real animal. Nothing here is an observation of biology.

Experiments 1 to 3 were run as first set up. After seeing them, experiment 4's sweep was made finer and experiment 5 was added.

## What is in the model

- **Cells.** An ordinary cell, a carrier of the new gene, and (in one experiment) a selfish cell.
- **The new gene.** It helps the colony and costs the cell that carries it. A colony made entirely of carriers leaves 50% more offspring. A carrier divides a little more slowly than its neighbours.
- **Colonies.** 300 colonies in each population. Each grows from a founding group of cells (the propagule) to 4,096 cells, then reproduces. Colonies that do better leave more offspring.
- **Propagule size.** The setting that matters most. One cell is an egg. 2,048 cells is a mesh that tears in half.
- **Mutation.** Each time a cell divides it has a 1 in 100,000 chance of gaining the gene and a 1 in 10,000 chance of losing it.
- **No microbes,** except in experiment 3.

Each setting was run in 20 separate populations. "Took over" means the gene ended in more than half of all cells.

## What it shows

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../figures/colony-model-dark.png">
  <img src="../../figures/colony-model-light.png" alt="A grid of simulation results. Columns are propagule size from 1 cell to 2,048 cells. Rows are the cost of the new gene to its cell, from none to 10%. With a one-cell or two-cell propagule the gene takes over in 20 of 20 runs at every cost. With a 2,048-cell propagule it takes over in 20 of 20 runs at no cost or 0.5% cost, 16 of 20 at 1%, and 0 of 20 at 2% or more.">
</picture>

### Where the model agrees with the conjecture

This is the conjecture's own case: a mesh that grows and breaks apart.

- **A mesh that tears in half cannot fix a costly body-level gene.** At a cost of 2% or more to the cell, the gene took over in 0 of 20 runs. The gene stays diluted among thousands of ordinary cells that divide faster.
- **It gets worse as the colony gets bigger** (experiment 5). The table gives the number of colony generations before the gene reached half of all cells in a mesh that tears in half.

  | Cells in the colony | Gene with no cost | Gene with a 0.5% cost |
  | ---: | ---: | ---: |
  | 64 | 466 | 332 |
  | 256 | 290 | 227 |
  | 1,024 | 298 | 452 |
  | 4,096 | 565 | 940 |
  | 16,384 | 1,168 | never, in 6,000 |
  | 65,536 | 2,980 | never, in 6,000 |
  | 262,144 | never, in 6,000 | never, in 6,000 |

- **Merging makes it worse** (experiment 2). When 5% of each propagule came from other colonies, a 128-cell propagule went from 16 of 20 runs to 0 of 20.
- **The mesh does not find the egg if large fragments have an edge** (experiment 4). Colonies started by tearing in half and were allowed to evolve their propagule size. When tearing in half gave a 46% head start over a single cell, propagules stayed large, the gene took over in 0 of 20 runs, and selfish cells came to make up more than half of all cells.
- **An outside editor gets past all of this** (experiment 3). At a setting where the sterile mesh failed in 20 of 20 runs, an editor that rewrote one whole colony in 10,000 per generation gave 20 of 20. This is close to built in: the model assumes an editor that writes the gene into every cell of a colony at once.

### Claude's pushback: the single-cell case

Claude also ran the case the conjecture disputes, a colony that reproduces through one cell, as most animals do through an egg. These results are Claude's objection to the conjecture, not a verdict on it.

- **With an egg, the sterile colony fixes the gene every time.** Starting each colony from one cell, the gene took over in 20 of 20 runs at every cost tested, up to 10%, in a median of about 40 to 60 generations. No microbes were involved.
- **Colony size does not slow the egg down.** From 64 cells to 262,144 cells the median stayed between 26 and 108 generations.
- **A smaller benefit only slows it** (experiment 1b). With a 5% benefit instead of 50%, the egg still gave 20 of 20, in a median of 470 generations.
- **Cheap genes fix even in the tearing mesh, at this size.** At 4,096 cells, a gene costing its cell 0.5% or nothing took over in 20 of 20 runs.
- **With no penalty for small propagules, the mesh finds the egg unaided.** In experiment 4 with no head start for large fragments, propagule size shrank from 2,048 cells to about 10, and the gene then took over in 19 of 20 runs.
- **Edits last after the editor leaves.** In experiment 3 the editor was removed a third of the way through. In the tearing mesh the gene was still in the majority 2,000 generations later in 56 of 60 runs.

### Leonhard's reply

The author does not accept the single-cell case as a test, and his reasons are part of the conjecture:

- **The mesh is not a body.** Being stuck to your own progeny is a harmful mutation, not an adaptation. "The cell wants to be free, like yeast." A beneficial mutation in a meshed cell would be one that cuts it loose.
- **A single-cell stage would not come back as a mesh.** A lineage that could pass through one free cell would stay free. The model assumes it rejoins every generation.
- **Mutations do not serve a mesh that does not yet act as one.** The model hands the colony a gene whose benefit exists only at the level of the whole. The conjecture's claim is that a selfish gene cannot produce such a thing unaided: "you don't get mutations that help some theoretical mesh."
- **The cell is not free to vary.** Each cell is already a truce between two genomes, and variation that upsets that truce is selected against.

## Where that leaves it

What the model does and does not cover:

- **It covers the mesh.** A colony that breaks apart cannot pass a costly new gene to the whole, and does worse the larger it is.
- **It does not cover the reply.** The model gives a cell no way to leave its colony and live free, and it assumes the body-level benefit instead of deriving it. So it cannot say whether a mesh would ever come to reproduce through a single cell and stay a mesh.
- **In this model the egg and the editor do the same job.** Each puts the new gene into every cell of a colony at once, so selection between colonies can act on it.

That leaves one question, and it is the conjecture's question: **can a mesh get a single-cell stage, and keep it, without help?** Leonhard says no. Claude's reading is that experiment 4 makes it depend on how much better a large fragment does than a single cell:

| Head start of tearing in half over a single cell | Runs where the mesh found the gene, with selfish cells arising | Without selfish cells |
| ---: | ---: | ---: |
| none | 19 of 20 | 19 of 20 |
| 4% | 14 of 20 | 3 of 20 |
| 8% | 5 of 20 | 1 of 20 |
| 16% | 1 of 20 | 0 of 20 |
| 46% | 0 of 20 | 0 of 20 |
| 114% | 0 of 20 | 0 of 20 |

Selfish cells push a mesh toward smaller propagules, as [Roze and Michod (2001)](https://doi.org/10.1086/323590) found in their own model. A version that lets a cell leave the colony, the missing piece the reply points to, was run on 21 December 2026 and is reported below.

## The calculation from a mesh with no single-cell stage

*Added 21 December 2026. The author asked for a calculation that starts where he starts: a mesh that has never passed through a single cell. Code: [`mesh_calculation.py`](mesh_calculation.py). It took about 20 minutes on eight cores.*

Everything in this section is a mesh of cells that reproduces only by tearing in half. The gene is the same as above: it helps the whole mesh (50% more offspring when every cell carries it) and costs the cell that carries it. Unless stated, there are 300 meshes, 20 runs per setting, and "took over" means the gene ended in more than half of all cells.

### Part 1. One mutation, by chance alone

One cell in one mesh gains the gene. Nothing selects between meshes. What is the chance the gene ends up in every cell of the mesh's descendants?

For small meshes this was simulated, 20 million mutations per setting, and compared with the standard formula for a harmful mutation drifting to fixation (Kimura 1962), which here is (e^c − 1) / (e^(Nc) − 1) for N cells and cost c. The two agree within a factor of three wherever both could be computed, and the formula errs in the mesh's favour ([`results/mesh1_one_mutation_check.csv`](results/mesh1_one_mutation_check.csv)). The formula then gives the number of mutations that must be tried, on average, for one to succeed:

| Cells in the mesh | No cost | Cost 0.0001% | Cost 0.01% | Cost 0.1% | Cost 1% |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | 64 | 64 | 64 | 66 | 89 |
| 1,024 | 1,024 | 1,024 | 1,100 | 1,800 | 2.8 million |
| 4,096 | 4,096 | 4,100 | 5,000 | 59,000 | 6 × 10^19 |
| 1 million | 1 million | 1.7 million | 10^47 | 10^437 | 10^4,345 |
| 1 billion | 1 billion | 10^440 | 10^43,433 | 10^434,297 | 10^4,342,947 |
| 1 trillion | 1 trillion | 10^434,300 | 10^43 million | 10^434 million | 10^4.3 billion |

For scale, the number of cell divisions in the whole history of life is very roughly 10^40. That figure is Claude's from general knowledge and is not sourced.

A mutation in an egg, by contrast, is in every cell of the body with a chance of 1.

### Part 2. Many meshes competing

Chance alone is not the only route. Meshes with more carriers leave more offspring, so selection between meshes can work on partial carriers. This is the route most favourable to the mesh. The table gives runs in which the gene took over, out of 20, within 6,000 generations ([`results/mesh2_largest_cost.csv`](results/mesh2_largest_cost.csv)).

| Cells in the mesh | Cost 0.05% | 0.1% | 0.2% | 0.5% | 1% | 2% | 5% | 10% |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 19 |
| 256 | 20 | 20 | 20 | 20 | 20 | 20 | 19 | 0 |
| 1,024 | 20 | 20 | 20 | 20 | 20 | 20 | 0 | 0 |
| 4,096 | 20 | 20 | 20 | 20 | 20 | 0 | 0 | 0 |
| 16,384 | 20 | 20 | 20 | 0 | 0 | 0 | 0 | 0 |
| 65,536 | 19 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 262,144 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

- **The largest cost a mesh can carry falls in step with its size.** From 4,096 cells up, the limit is roughly 50 divided by the number of cells: about 1% at 4,096 cells, 0.3% at 16,384, 0.07% at 65,536.
- **At 262,144 cells nothing took over,** at any cost tried, down to 0.05%. The earlier experiment 5 found the same for a gene with no cost at all.
- **Where the gene does take over, it takes longer in a bigger mesh.** At a cost of 0.05% the median was 222 generations at 64 cells, 593 at 4,096 and 4,092 at 65,536.
- **Ten times as many meshes did not move the limit.** With 3,000 meshes, a 4,096-cell mesh still carried 1% and failed at 2%, and a 65,536-cell mesh still failed at 0.5%.
- **The model's mutation rate is generous.** With the gene arising 100 times less often, the tearing mesh took over in 0 to 4 of 20 runs at every size and cost tried. An egg at the same low rate took over in 12 to 17 of 20, whatever the size or cost ([`results/mesh4a_egg_low_mutation.csv`](results/mesh4a_egg_low_mutation.csv)).

*Extrapolation, not a result.* If the limit of 50 divided by the number of cells held beyond the sizes simulated, a mesh of a million cells could carry a gene costing its cell no more than about 0.005%, and a mesh of a billion cells no more than about 0.000005%. The largest mesh simulated has 262,144 cells.

### Part 3. The way out

This is the piece the author's reply said was missing: a cell can leave ([`results/mesh3_way_out.csv`](results/mesh3_way_out.csv)). Two kinds of leaving were tried, at a cost of 2%, which a 4,096-cell tearing mesh cannot carry.

**A cell mutates to live free, and its descendants stay free.**

| Fitness of a free cell against a cell in a mesh | Runs where the gene took over | Runs where free cells replaced the meshes |
| ---: | ---: | ---: |
| 10% lower | 1 of 80 | 0 of 80 |
| 2% lower | 0 of 80 | 0 of 80 |
| equal | 0 of 80 | 1 of 80 |
| 2% higher | 0 of 80 | 3 of 80 |
| 10% higher | 0 of 80 | 12 of 80 |

Leaving to live free never helped the gene. Where living free paid, the meshes began to be replaced by free cells, and the replacement was still spreading when the runs ended at 3,000 generations. (The one success in the first row came from a run that also had shed single cells, below.)

**A single cell is shed that still sticks to its daughters.** It regrows a whole mesh, which is therefore a clone. This is a single-cell start by accident. It is not inherited: the new mesh goes back to tearing in half.

| Chance per cell per generation of being shed | Meshes started from one cell, per generation, out of 300 | Runs where the gene took over, 4,096 cells | 65,536 cells |
| ---: | ---: | ---: | ---: |
| none | 0 | 0 of 20 | 0 of 20 |
| 1 in a million | 0.0002 | 0 of 20 | 0 of 20 |
| 1 in 100,000 | 0.003 | 1 of 20 | 0 of 20 |
| 1 in 10,000 | 0.03 | 1 of 20 | 0 of 20 |
| 1 in 1,000 | 0.3 | 8 of 20 | 4 of 20 |

- **Rare accidents do not rescue the gene in a small world.** With 300 meshes, the gene began to take over only when about one mesh in a thousand, each generation, started from a single cell.
- **A head start for large fragments makes it harder.** When a half-mesh did 46% better than a single cell, the last row fell from 8 of 20 to 4 of 20.
- **At a cost of 10% no rate of shedding tried was enough.**
- **A bigger world shortens the wait.** What limits the rescue is how often a shed cell happens to be a carrier, and that grows with the number of meshes. With 10,000 meshes and shedding of 1 in 100,000, the gene took over in 6 of 12 runs; with 300 meshes at the same rate, 1 of 20 ([`results/mesh4b_more_meshes.csv`](results/mesh4b_more_meshes.csv)). These runs are few and the counts are noisy.

### Where the calculation agrees with the conjecture

- **In a mesh that only ever tears in half, the author's claim of scale holds in this model.** By chance alone the numbers pass any physical limit at a million cells. With selection between meshes, the cost a mesh can carry shrinks in proportion to its size, and at a quarter of a million cells nothing took over.
- **The way out the author describes does not help the mesh.** A cell that leaves to live free takes nothing back to the mesh, and where freedom pays the mesh dissolves.

### Claude's pushback

- **The result is conditional on the premise.** It shows what follows if a mesh has no single-cell start. It does not show that real meshes have none. Filaments and clusters break at random places, and a break that frees one cell is a single-cell start.
- **Very rare single-cell starts are enough in a large world.** The wait depends on the number of meshes multiplied by the rate of shedding. Three hundred meshes needed shedding of about 1 in 1,000. By the same arithmetic a billion meshes would need about 1 in a billion. That is an extrapolation from the trend in part 3, and the runs behind it are few.
- **Genes that cost the cell almost nothing are slowed, not stopped.** Part 1's first column is the size of the mesh, not an impossible number.
- **Everything here inherits the model's limits:** one gene, complete in one mutation, with its benefit assumed.

### Leonhard's reply

*21 December 2026. The wording is Claude's, set down at the author's direction from his statement of that date; the sentence in quotation marks is his. The full reply is in [section 1 of the paper](../../evolutionary_mechanism.md).*

- **A single cell can regrow a mesh, and selection works against it.** The author accepts the accident happens. He holds that the regrown mesh loses to cells that stay free, as conjoined twins would lose to a single body, and that a cell which breaks off carries the mutations that served it as a cell, not ones that serve a colony.
- **The calculation shifts the burden.** An account that begins with an egg has not said how a mesh came to have one. He asks any competing account to say how a mesh first reproduced through a single cell, with the little variation a eukaryotic cell tolerates, against the competing interests of its cells, and without assuming a colony-level individual in advance.
- **He wants it tested.** "I want my model to die so I can move on to other things, or survive so that I may move on to other things."

*Claude's note.* The first point is the free-living case of part 3: where living free paid, the meshes were replaced. The model cannot show that other accounts are wrong. It puts a number on what they must explain.

**The author on why the single-cell case is not a good test.** *22 December 2026, in his words. One sentence is omitted where marked, and words he typed in capitals are set in italics.* "Yeah, the selfish cell would want the option to bail. *It doesn't matter if he doesn't want the other cells to bail*, it only matters to him that he has that option for selection purposes. What I meant by reproducing the colony unmutated is creating an entire body with one random mutation that benefits the colony when it's fully formed again. That's not how random mutation works. A quadrillion mutations wouldn't benefit 'the colony' because the gene has no idea what that even is. The logic would always be 'I'm better off without conjoined progeny.' 'Well what if we chained you to a rock, huh? Maybe there's an evolutionary benefit to that.' … It's basic game theory, though. It's like 'maybe things are better if I'm in prison.' Uh, better for whom? Not you. Your evolutionary fitness is severely limited. 'No, I mean for society.' Okay, but that's not *you*. 'But maybe society is better off without me.' Yeah, maybe, but that doesn't matter because *you* will not be better off."

*Claude's pushback on this, which is not the author's view.* The standard reply turns on who "you" is. In a body regrown from one cell, every other cell carries the same genes. Selection counts copies of a gene wherever they sit, so a gene can gain while the cell it sits in loses, provided the other cells are its copies. On that account the gene needs no idea of a colony. Claude also notes where the author and the standard account agree: the cells of bodies alive today are held in exactly this way, and most never reproduce on their own. The disagreement is over what first held them. The model's part 3 sides with the author on one point: wherever living free paid better than staying, free cells replaced the meshes.

## The single-cell case with a rarer mutation, and with cancer

*Added 22 December 2026 at the author's request. Code: [`rare_mutation.py`](rare_mutation.py). It took about 17 minutes on eight cores.*

**The author's objection,** in his words of that date: "my understanding is that you ran it with impossible logic where the single cell had a random mutation that either would or wouldn't help the colony, then applied natural selection. If that's true, I'd add the actual statistical chance a mutation would benefit the colony (which, if you do it right, is Boltzmann Brain levels of improbable)." He also asked for the cost of a body that carries the mutation, grows, and then dies of cancer.

**He is right about what was assumed.** Every run above gave each cell division a 1 in 100,000 chance of producing a gene that helps the whole colony, or 1 in 10 million in one set of runs. Neither figure was measured. This section makes that chance the variable.

Everything here is a colony that regrows from one cell to 4,096 cells. The gene costs its cell 2%. There are 20 runs per setting.

### Part A. Making the mutation rarer

| Chance per cell division of gaining the gene | 300 colonies, 50% benefit | 3,000 colonies, 50% benefit | 300 colonies, 5% benefit |
| ---: | ---: | ---: | ---: |
| 1 in 10,000 | 18 | | 100 |
| 1 in 100,000 | 36 | | 398 |
| 1 in a million | 498 | 46 | 2,292 |
| 1 in 10 million | 4,876 | 338 | 28,731 |
| 1 in 100 million | 17,397 | 3,275 | |

The figures are the median number of colony generations before the gene was in more than half of all cells. The gene took over in 20 of 20 runs at every setting; the slowest single run took 239,208 generations ([`results/egg1_rare_mutation.csv`](results/egg1_rare_mutation.csv)).

- **A rarer mutation is slower in proportion, and is never stopped.** Ten times rarer means about ten times the wait. Ten times as many colonies means about a tenth of the wait.
- **The rule that fits these runs.** Count one colony living for one generation as one colony lifetime. With a 50% benefit the gene took over after roughly 0.1 colony lifetimes divided by the chance per division. With a 5% benefit it was roughly 1 divided by the chance.

### What the rule gives for a real mutation

*This is an extrapolation by Claude, not a result. The rarest mutation simulated is 1 in 100 million.* The chance of a change at any one base of DNA in one cell division is taken as 1 in 10 billion. That is Claude's figure from general knowledge of the measurements in yeast and in a single-celled green alga ([Zhu et al. 2014](https://doi.org/10.1073/pnas.1323011111); [Ness et al. 2015](https://doi.org/10.1101/gr.191494.115)); the abstracts of those papers do not state it, and it has not been checked against their full text.

| What has to happen in one cell division | Chance | Colony lifetimes needed |
| --- | ---: | ---: |
| Any one of about 1,000 changes that would break one gene (the number 1,000 is an assumption) | 1 in 10 million | 1 million to 10 million |
| One particular base change | 1 in 10^10 | 10^9 to 10^10 |
| Two particular changes at once | 1 in 10^20 | 10^19 to 10^20 |
| Three at once | 1 in 10^30 | 10^29 to 10^30 |
| Five at once | 1 in 10^50 | 10^49 to 10^50 |
| Ten at once | 1 in 10^100 | 10^99 to 10^100 |

For scale, a billion colonies kept for a billion generations is 10^18 colony lifetimes. The roughly 10^40 cell divisions in the history of life, the unsourced figure used above, would make at most about 10^36 colonies of this size.

- **A benefit that takes one change is within reach.**
- **A benefit that needs three or more particular changes at once is out of reach of any population,** and five at once is beyond every cell division there has ever been. For anything of that kind the author's description holds in this model.
- **The model cannot say which kind a real body-level adaptation is.** That is the question the two accounts divide on. The standard account holds that such adaptations are reached one change at a time, each kept because it helps or does no harm. The author holds that a major adaptation is not reachable that way.

### Part B. Cancer

A cell can turn selfish at any division. A selfish cell divides faster, and a body leaves fewer offspring in proportion to its share of selfish cells; a body made entirely of them leaves none. The gene arises at 1 in 100,000 per division ([`results/egg2_cancer.csv`](results/egg2_cancer.csv)).

| Chance per cell division of turning selfish | Selfish cells divide 10% faster | Twice as fast | With the rule that a body dies if more than 1% of its cells are selfish |
| ---: | ---: | ---: | ---: |
| none | 20 of 20 | 20 of 20 | 20 of 20 |
| 1 in a million | 20 of 20 | 20 of 20 | 20 of 20 |
| 1 in 100,000 | 20 of 20 | 20 of 20 | 20 of 20 |
| 1 in 10,000 | 20 of 20 | 20 of 20 | 20 of 20 |
| 1 in 1,000 | 20 of 20 | 20 of 20 | 20 of 20 |
| 1 in 100 | 20 of 20 | 20 of 20 | every body died, in 20 of 20 runs |

- **Cancer did not hold the gene back.** The wait stayed between about 30 and 80 generations at every rate. A body that starts from one cell starts clean, so selfish cells are not handed on unless the founding cell is one, and that body leaves nothing.
- **When cancer is common enough to kill, it kills every body,** with the gene or without it. At 1 in 100 a body grown from a healthy cell was about 16% selfish, and none stayed under the 1% limit.
- **These bodies are small.** A body of 4,096 cells is 12 rounds of division from its founding cell. A body of trillions is about 40 rounds, with far more divisions in which a selfish cell can arise. The model does not reach that size, so it cannot say what cancer does to a large body.

### Where this agrees with the conjecture

- **The supply of helpful mutations was assumed, as the author said.**
- **If a body-level adaptation needs several particular changes to arrive together in one cell, no number of bodies is enough,** egg or no egg.

### Claude's pushback

- **The improbability comes from requiring the changes at once.** One change at a time, the same rule gives waits a large population can meet. Nothing in the model shows that the changes must come together.
- **A single change that makes cells stay together has been reported.** In yeast, breaking one gene (*ACE2*) leaves daughter cells attached to their mothers ([Ratcliff et al. 2015](https://doi.org/10.1038/ncomms7102)). The author's position on the yeast experiments is in [the paper](../../evolutionary_mechanism.md).
- **The benefit is still assumed.** The model says how long a helpful gene takes to arrive and spread. It does not say that any single change helps a colony.

## What the model leaves out

- **A way out.** In experiments 1 to 5 a cell cannot leave its colony. The calculation of 21 December 2026, above, adds two ways of leaving.
- **Size.** The largest colony here has 262,144 cells. An animal has trillions.
- **Only one gene, in one step.** The gene appears complete by a single mutation.
- **The benefit is assumed.** The model does not say where a body-level benefit comes from.
- **The editor is assumed.** It is given the gene and the ability to write it. Where it got either is outside the model.
- **Growing time.** A colony starting from one cell needs more cell divisions to reach full size. The model charges for that only through the head-start setting in experiment 4.
- **Sex, development and division of labour** are all absent.
- **300 colonies.** Small populations drift more than large ones, and here that helps the tearing mesh.

## Run it

```bash
cd analysis/colony-model
python3 colony_model.py --selftest   # two checks against results known in advance
python3 colony_model.py              # all five experiments, about 10 minutes on eight cores
python3 figures.py                   # redraws the figure from results/
python3 mesh_calculation.py --selftest   # checks the mesh calculation against the earlier model
python3 mesh_calculation.py          # the calculation of 21 December 2026, about 20 minutes
```

Requires Python 3.9+ and numpy. The figure also needs matplotlib. Seeds are fixed in the script, so the tables in `results/` reproduce.

| File | Experiment |
| --- | --- |
| `results/exp1_unaided.csv` | Sterile colonies. Propagule size against cost to the cell. |
| `results/exp1b_benefit.csv` | The same at smaller benefits to the colony. |
| `results/exp2_mixing.csv` | Part of each propagule comes from other colonies. |
| `results/exp3_editor.csv` | An outside editor writes the gene, then is removed. |
| `results/exp4_evolving_bottleneck.csv`, `exp4_trajectory.csv` | Propagule size is allowed to evolve. |
| `results/exp5_colony_size.csv` | Colony size from 64 to 262,144 cells. |

The model was written and run by Claude (Anthropic) at the author's request. The reference was checked against PubMed.
