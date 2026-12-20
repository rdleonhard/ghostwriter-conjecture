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

Selfish cells push a mesh toward smaller propagules, as [Roze and Michod (2001)](https://doi.org/10.1086/323590) found in their own model. A next version of this model should let a cell leave the colony, which is the missing piece the reply points to.

## What the model leaves out

- **A way out.** A cell cannot leave its colony. This is the gap Leonhard's reply turns on.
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
