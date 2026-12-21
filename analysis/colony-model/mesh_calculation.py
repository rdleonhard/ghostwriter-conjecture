#!/usr/bin/env python3
"""
The calculation from a mesh with no single-cell stage.

Asked for by the author on 21 December 2026. The earlier model in this folder
(colony_model.py) compared a mesh with an egg. This script starts where the
author starts: a mesh of N cells that reproduces only by tearing in half, and
asks how a new gene that helps the whole mesh and costs its own cell can come
to be carried by every cell.

It is a model, not evidence. It shows what follows from its assumptions.

    Part 1  One new mutation in one cell of one mesh lineage. No selection
            between meshes. What is the chance it ends up in every cell?
            Simulated for small meshes and compared with the textbook formula,
            which is then used for sizes that cannot be simulated.
    Part 2  Many meshes competing, so selection between meshes can act on
            partial carriers. What is the largest cost to the cell at which
            the gene still takes over, and how does that fall with mesh size?
    Part 3  The way out. Cells can leave: either a cell is shed that still
            sticks to its daughters (an accidental single-cell start), or a
            cell mutates to live free. What changes?
    Part 4  Two checks: the egg at the same low mutation rate, and whether
            more meshes shorten the wait for an accidental single-cell start.

Requires Python 3.9+ and numpy. Imports the earlier model for Part 2.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import math
import os
import time
from dataclasses import dataclass, replace, asdict
from multiprocessing import Pool

import numpy as np

from colony_model import Params, simulate, summarise

HERE = os.path.dirname(os.path.abspath(__file__))


# ----------------------------------------------------------------------------
# Part 1. One mutation, one mesh lineage, no selection between meshes
# ----------------------------------------------------------------------------

def fix_prob_formula(N: float, c: float) -> float:
    """Chance that one new copy among N cells reaches every cell.

    Diffusion result (Kimura 1962) with the drift this life cycle produces.
    Tearing in half and regrowing gives a variance of 2p(1-p)/N per cycle, so
    the effective number of cells is N/2 and the exponent is N*c, not 2*N*c.
    c > 0 is a cost to the cell, c < 0 an advantage, c = 0 neutral.
    """
    if c == 0:
        return 1.0 / N
    x = N * c
    if x > 700:           # too small for a float: caller should use the log
        return 0.0
    return math.expm1(c) / math.expm1(x)


def log10_fix_prob(N: float, c: float) -> float:
    """log10 of the same quantity, safe for any size."""
    if c == 0:
        return -math.log10(N)
    x = N * c
    if x > 50:
        return math.log10(math.expm1(c)) - x / math.log(10)
    return math.log10(math.expm1(c) / math.expm1(x))


def _fix_job(args):
    N, c, reps, seed = args
    rng = np.random.default_rng(seed)
    half = N // 2
    fixed = 0
    done = 0
    batch = 500_000
    while done < reps:
        m = min(batch, reps - done)
        a = np.ones(m, dtype=np.int64)          # one carrier among N cells
        alive = np.ones(m, dtype=bool)
        while alive.any():
            idx = np.nonzero(alive)[0]
            x = a[idx]
            # tear in half: the daughter mesh gets N/2 cells at random
            x = rng.hypergeometric(x, N - x, half)
            # regrow to N: every cell divides once, carriers a little slower
            fa = x * (1.0 - c)
            p = fa / (fa + (half - x))
            x = rng.binomial(N, p)
            a[idx] = x
            gone = x == 0
            full = x == N
            fixed += int(full.sum())
            alive[idx[gone | full]] = False
        done += m
    return dict(N=N, cost=c, mutations_tried=reps, reached_every_cell=fixed,
                simulated=fixed / reps, formula=fix_prob_formula(N, c))


def part1(out, workers, quick):
    reps = 400_000 if quick else 20_000_000
    grid = [(64, 0.0), (64, 0.01), (64, 0.02), (64, 0.05), (64, 0.1),
            (256, 0.0), (256, 0.01), (256, 0.02), (256, 0.05),
            (1024, 0.0), (1024, 0.005), (1024, 0.01)]
    jobs = [(N, c, reps, 600 + i) for i, (N, c) in enumerate(grid)]
    with Pool(workers) as pool:
        rows = pool.map(_fix_job, jobs)
    _write(os.path.join(out, "mesh1_one_mutation_check.csv"), rows)

    # the formula at sizes that cannot be simulated
    rows = []
    for N in [64, 1024, 4096, 10**5, 10**6, 10**9, 10**12]:
        for c in [0.0, 1e-6, 1e-4, 1e-3, 1e-2]:
            rows.append(dict(cells_in_mesh=N, cost=c,
                             log10_chance=round(log10_fix_prob(N, c), 2),
                             log10_tries_needed=round(-log10_fix_prob(N, c), 2)))
    _write(os.path.join(out, "mesh1_one_mutation_formula.csv"), rows)


# ----------------------------------------------------------------------------
# Part 2. Many meshes competing. Largest cost the mesh can carry, by size
# ----------------------------------------------------------------------------

def _job2(p: Params) -> dict:
    return summarise(p, simulate(p))


def part2(out, workers, quick):
    base = Params(G=1500 if quick else 6000, R=6 if quick else 20, M=100 if quick else 300)
    sizes = [6, 8, 10, 12, 14, 16, 18]
    costs = [0.0005, 0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1]
    jobs = [replace(base, N_log2=nl, k_log2=nl - 1, c=c, seed=7000 + i)
            for i, (nl, c) in enumerate(itertools.product(sizes, costs))]
    # the same with a realistic, much lower chance of the gene arising
    jobs += [replace(base, N_log2=nl, k_log2=nl - 1, c=c, mu=1e-7, nu=1e-6, seed=7500 + i)
             for i, (nl, c) in enumerate(itertools.product([8, 12, 16], [0.0, 0.001, 0.005, 0.02]))]
    # and with ten times as many meshes
    if not quick:
        jobs += [replace(base, N_log2=nl, k_log2=nl - 1, c=c, M=3000, R=6, seed=7800 + i)
                 for i, (nl, c) in enumerate(itertools.product([12, 16], [0.005, 0.01, 0.02, 0.05]))]
    t0 = time.time()
    with Pool(workers) as pool:
        rows = pool.map(_job2, jobs)
    _write(os.path.join(out, "mesh2_largest_cost.csv"), rows)
    print(f"  part 2: {len(rows)} settings, {time.time() - t0:.0f}s")


# ----------------------------------------------------------------------------
# Part 3. The way out
# ----------------------------------------------------------------------------

@dataclass(frozen=True)
class Leave:
    N_log2: int = 12
    M: int = 300
    R: int = 20
    G: int = 3000
    b: float = 0.5        # benefit to a mesh made entirely of carriers
    c: float = 0.02       # cost to the carrier cell
    mu: float = 1e-5      # gain of the gene, per cell per division
    nu: float = 1e-4      # loss of the gene
    gamma: float = 0.0    # head start of a half-mesh over a single cell: x (k/N)**gamma
    shed: float = 0.0     # chance per cell per generation of being shed as a single cell
                          # that still sticks to its daughters (an accidental egg)
    free: float = 0.0     # chance per cell per generation of mutating to live free
    back: float = 0.0     # chance per free cell per generation of mutating back to sticking
    phi: float = 1.0      # fitness of a free cell relative to a cell in an ordinary mesh
    seed: int = 1


def simulate_leave(p: Leave):
    """A mesh that tears in half, in which single cells can leave.

    Each of M places holds either a mesh of N cells or N free cells. Meshes
    reproduce by tearing in half. Offspring places are filled in proportion to
    the weight of each source:
        a mesh                       (1 + b * share of carriers)
        a shed sticky cell           the same, x 1/N, x the single-cell penalty
        a free-living mutant         phi / N
        a place of free cells        phi
        a back-mutant to sticking    1/N x the single-cell penalty
    A shed sticky cell regrows a whole mesh from one cell, so that mesh is a
    clone. Its own offspring go back to tearing in half: the single-cell start
    is an accident and is not inherited.
    """
    rng = np.random.default_rng(p.seed)
    R, M, NL = p.R, p.M, p.N_log2
    N = 1 << NL
    kmax = NL - 1
    pen1 = 2.0 ** (p.gamma * (0 - kmax))   # a single cell against a half-mesh

    start = np.full((R, M), kmax, dtype=np.int64)   # this generation's starting size (log2)
    a = np.zeros((R, M), dtype=np.int64)            # carriers in the starting group
    is_free = np.zeros((R, M), dtype=bool)
    first_half = np.full(R, -1, dtype=np.int64)
    egg_founded = np.zeros(R, dtype=np.int64)       # meshes founded from a shed single cell
    offs = np.arange(R)[:, None]

    for g in range(p.G):
        n = np.left_shift(1, start)
        w = n - a
        for _ in range(NL):
            active = (n < N) & ~is_free
            if not active.any():
                break
            n2 = np.where(active, n * 2, n)
            fa = a * (1.0 - p.c)
            pa = np.divide(fa, fa + w, out=np.zeros(fa.shape), where=(fa + w) > 0)
            a2 = rng.binomial(n2, pa)
            w2 = n2 - a2
            to_a = rng.binomial(w2, p.mu) if p.mu > 0 else 0
            to_w = rng.binomial(a2, p.nu) if p.nu > 0 else 0
            a2 = a2 + to_a - to_w
            w2 = w2 - to_a + to_w
            a = np.where(active, a2, a)
            w = np.where(active, w2, w)
            n = n2
        a = np.where(is_free, 0, a)

        fA = a / N
        mesh = ~is_free
        n_mesh = np.maximum(mesh.sum(axis=1), 1)
        gA = (fA * mesh).sum(axis=1) / n_mesh        # share of carriers among mesh cells
        share_free = is_free.mean(axis=1)
        newly = (first_half < 0) & (gA > 0.5) & (share_free < 0.5)
        first_half[newly] = g

        base = 1.0 + p.b * fA
        # counts of single cells leaving each place this generation
        shed_n = rng.poisson(p.shed * N, size=(R, M)) * mesh if p.shed > 0 else np.zeros((R, M), dtype=np.int64)
        shed_a = rng.binomial(shed_n, np.clip(fA, 0, 1))
        shed_w = shed_n - shed_a
        leave_n = rng.poisson(p.free * N, size=(R, M)) * mesh if p.free > 0 else np.zeros((R, M), dtype=np.int64)
        back_n = rng.poisson(p.back * N, size=(R, M)) * is_free if p.back > 0 else np.zeros((R, M), dtype=np.int64)

        w0 = np.where(is_free, p.phi, base)                       # the place itself
        w1 = (shed_a / N) * pen1 * base                           # shed carrier; weight follows the parent's output
        w2_ = (shed_w / N) * pen1 * base + (back_n / N) * pen1    # shed ordinary cell, or a back-mutant
        w3 = (leave_n / N) * p.phi                                # free-living mutant
        W = np.concatenate([w0, w1, w2_, w3], axis=1)             # R x 4M
        cum = np.cumsum(W, axis=1)
        cum = cum / cum[:, -1:]
        u = rng.random((R, M))
        idx = np.searchsorted((cum + offs).ravel(), (u + offs).ravel()).reshape(R, M) - offs * 4 * M
        idx = np.clip(idx, 0, 4 * M - 1)
        kind = idx // M
        par = idx % M
        pa_ = np.take_along_axis(a, par, axis=1)
        pfree = np.take_along_axis(is_free, par, axis=1)

        new_free = ((kind == 0) & pfree) | (kind == 3)
        from_mesh = (kind == 0) & ~pfree
        half = rng.hypergeometric(np.where(from_mesh, pa_, 0), np.where(from_mesh, N - pa_, N), N // 2)
        a = np.where(from_mesh, half, 0)
        a = np.where(kind == 1, 1, a)
        start = np.where((kind == 1) | (kind == 2), 0, kmax)
        is_free = new_free
        egg_founded += ((kind == 1) | (kind == 2)).sum(axis=1)

    return dict(final_A=gA, final_free=share_free, first_half=first_half,
                egg_founded_per_gen=egg_founded / p.G)


def _job3(p: Leave) -> dict:
    out = simulate_leave(p)
    took = out["first_half"] >= 0
    row = asdict(p)
    row.update(
        N=1 << p.N_log2, runs=p.R,
        head_start_of_half_mesh=round(2.0 ** (p.gamma * (p.N_log2 - 1)) - 1.0, 3),
        runs_gene_took_over=int(((out["final_A"] > 0.5) & (out["final_free"] < 0.5)).sum()),
        runs_mesh_dissolved=int((out["final_free"] > 0.5).sum()),
        mean_final_share_free=float(out["final_free"].mean()),
        mean_final_gene_in_meshes=float(out["final_A"].mean()),
        median_gen_to_half=(float(np.median(out["first_half"][took])) if took.any() else ""),
        meshes_founded_from_one_cell_per_gen=float(out["egg_founded_per_gen"].mean()),
    )
    return row


def part3(out, workers, quick):
    base = Leave(G=600 if quick else 3000, R=6 if quick else 20, M=100 if quick else 300)
    sheds = [0.0, 1e-9, 1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3]
    # 3a. accidental single-cell starts, at a cost the tearing mesh cannot carry
    jobs = [replace(base, N_log2=nl, shed=s, gamma=gm, seed=8000 + i)
            for i, (nl, gm, s) in enumerate(itertools.product([12, 16], [0.0, 0.05], sheds))]
    # 3b. a higher cost
    jobs += [replace(base, c=0.1, shed=s, seed=8300 + i) for i, s in enumerate(sheds)]
    # 3c. cells that mutate to live free
    jobs += [replace(base, free=1e-6, back=bk, phi=ph, shed=s, seed=8500 + i)
             for i, (ph, bk, s) in enumerate(itertools.product([0.9, 0.98, 1.0, 1.02, 1.1], [0.0, 1e-6], [0.0, 1e-5]))]
    t0 = time.time()
    with Pool(workers) as pool:
        rows = pool.map(_job3, jobs)
    _write(os.path.join(out, "mesh3_way_out.csv"), rows)
    print(f"  part 3: {len(rows)} settings, {time.time() - t0:.0f}s")


def part4(out, workers, quick):
    """Two checks on how the results above should be read."""
    base = Params(G=1500 if quick else 6000, R=6 if quick else 20, M=100 if quick else 300)
    # 4a. the egg, at the same low chance of the gene arising as in part 2, for a fair comparison
    jobs = [replace(base, N_log2=nl, k_log2=0, c=c, mu=1e-7, nu=1e-6, seed=9000 + i)
            for i, (nl, c) in enumerate(itertools.product([8, 12, 16], [0.0, 0.001, 0.005, 0.02]))]
    with Pool(workers) as pool:
        rows = pool.map(_job2, jobs)
    _write(os.path.join(out, "mesh4a_egg_low_mutation.csv"), rows)
    # 4b. does the wait for an accidental single-cell start shrink as the number of meshes grows?
    lb = Leave(G=600 if quick else 3000, R=6 if quick else 12)
    jobs = [replace(lb, M=M, shed=s, seed=9500 + i)
            for i, (M, s) in enumerate([(300, 1e-3), (300, 1e-4), (3000, 1e-4), (3000, 1e-5), (10000, 1e-5)])]
    with Pool(workers) as pool:
        rows = pool.map(_job3, jobs)
    _write(os.path.join(out, "mesh4b_more_meshes.csv"), rows)


def selftest():
    # with no shedding and no free cells, simulate_leave must agree with the earlier model
    for c, expect in [(0.0, "all"), (0.05, "none")]:
        out = simulate_leave(Leave(c=c, G=1500, R=10, seed=3))
        took = int((out["final_A"] > 0.5).sum())
        ref = simulate(Params(k_log2=11, c=c, G=1500, R=10, seed=3))
        took_ref = int((ref["final_A"] > 0.5).sum())
        print(f"  cost {c}: new code {took}/10, earlier model {took_ref}/10 (expected {expect})")
        assert (took >= 9 and took_ref >= 9) if expect == "all" else (took == 0 and took_ref == 0)
    # a neutral mutation must reach every cell about 1 time in N
    r = _fix_job((64, 0.0, 2_000_000, 11))
    print(f"  neutral, 64 cells: {r['simulated']:.5f} (expected {1/64:.5f})")
    assert abs(r["simulated"] - 1 / 64) < 0.001
    print("  selftest passed")


def _write(path, rows):
    with open(path, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        wr.writeheader()
        wr.writerows(rows)
    print(f"  wrote {path} ({len(rows)} rows)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--only", choices=["1", "2", "3", "4"])
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    os.makedirs(args.out, exist_ok=True)
    for key, fn in {"1": part1, "2": part2, "3": part3, "4": part4}.items():
        if args.only and args.only != key:
            continue
        print(f"part {key}")
        fn(args.out, args.workers, args.quick)


if __name__ == "__main__":
    main()
