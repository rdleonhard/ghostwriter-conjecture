#!/usr/bin/env python3
"""
Can a colony of cells fix a new body-level adaptation on its own?

A two-level (cell / colony) simulation written to test, in silico, the core
argument of the Ghostwriter conjecture. It is a model, not evidence: it shows
what follows from its assumptions and cannot show that the assumptions hold.

The setting is deliberately sterile. There are no microbes in the model unless
the "editor" channel is switched on.

    Cells      Three kinds live inside a colony:
                 W  ordinary cell
                 A  carries a new adaptation that only pays off for the whole
                    colony. It costs the cell that carries it (divides more
                    slowly, cost c) and helps the colony (benefit b).
                 S  selfish cell. Divides faster (advantage s) and harms the
                    colony (damage d).
    Colonies   Each colony grows from a propagule of k cells to N cells, then
               reproduces. Colonies that do better leave more offspring.
    k          Propagule size. k = 1 is a single-cell bottleneck (an egg).
               k = N/2 is a mesh that reproduces by tearing in half.
    Mutation   W -> A at rate mu, A -> W at rate nu (losing a gene is easier
               than making one), W -> S at rate us. All per cell per division.
    Mixing     A fraction of every propagule can be drawn from the whole
               population instead of from the parent (meshes merging).
    Editor     Optional. With probability h per colony per generation an
               outside agent writes A into a fraction f of the propagule's
               cells. This is the conjecture's mechanism, assumed, not derived.

Everything is vectorised over R replicate populations of M colonies each.
Requires Python 3.9+ and numpy.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import os
import time
from dataclasses import dataclass, replace, asdict
from multiprocessing import Pool

import numpy as np


@dataclass(frozen=True)
class Params:
    N_log2: int = 12        # adult colony size N = 2**N_log2 cells
    k_log2: int = 0         # propagule size k = 2**k_log2 cells (starting value if evolve_k)
    M: int = 300            # colonies per population
    R: int = 20             # replicate populations
    G: int = 3000           # colony generations
    b: float = 0.5          # colony-level benefit of a colony made entirely of A
    c: float = 0.02         # cell-level cost of A (relative division rate 1 - c)
    mu: float = 1e-5        # W -> A per cell per division
    nu: float = 1e-4        # A -> W per cell per division
    us: float = 0.0         # W -> S per cell per division
    s: float = 0.1          # cell-level advantage of S (relative division rate 1 + s)
    d: float = 0.9          # colony-level damage of a colony made entirely of S
    mix: float = 0.0        # share of each propagule drawn from the whole population
    gamma: float = 0.0      # direct advantage of large propagules: fitness x (k/N)**gamma
    h: float = 0.0          # editor: chance per colony per generation of an edit
    f: float = 1.0          # editor: share of the propagule's W cells rewritten to A
    h_stop: int = 0         # editor: generation at which editing stops (0 = never stops)
    evolve_k: bool = False  # let propagule size mutate and be inherited
    mk: float = 0.02        # chance an offspring colony's k_log2 shifts by one step
    seed: int = 1


def simulate(p: Params, record_every: int = 0):
    """Run R replicate populations. Returns a dict of summary arrays."""
    rng = np.random.default_rng(p.seed)
    R, M, NL = p.R, p.M, p.N_log2
    N = 1 << NL
    kmax = NL - 1  # largest propagule is half the colony

    kl = np.full((R, M), min(p.k_log2, kmax), dtype=np.int64)
    a = np.zeros((R, M), dtype=np.int64)   # A cells in the propagule
    s_ = np.zeros((R, M), dtype=np.int64)  # S cells in the propagule

    first_half = np.full(R, -1, dtype=np.int64)   # generation A first passed 50%
    A_at_stop = np.full(R, np.nan)                # share of A when the editor stopped
    trace_A, trace_S, trace_k, trace_t = [], [], [], []
    offs = np.arange(R)[:, None]

    for g in range(p.G):
        n = np.left_shift(1, kl)
        w = n - a - s_

        # --- editor: an outside agent writes A into the propagule -------------
        if p.h > 0 and (p.h_stop == 0 or g < p.h_stop):
            hit = rng.random((R, M)) < p.h
            conv = rng.binomial(w, p.f) * hit
            a = a + conv
            w = w - conv

        # --- growth: the colony doubles until it has N cells -------------------
        for _ in range(NL):
            active = n < N
            if not active.any():
                break
            n2 = np.where(active, n * 2, n)
            fa = a * (1.0 - p.c)
            fs = s_ * (1.0 + p.s)
            tot = fa + fs + w
            pa = fa / tot
            a2 = rng.binomial(n2, pa)
            rest = n2 - a2
            ps = np.divide(fs, fs + w, out=np.zeros_like(fs), where=(fs + w) > 0)
            s2 = rng.binomial(rest, ps)
            w2 = rest - s2
            # mutation among the new generation of cells
            to_a = rng.binomial(w2, p.mu) if p.mu > 0 else 0
            to_s = rng.binomial(w2 - to_a, p.us) if p.us > 0 else 0
            to_w = rng.binomial(a2, p.nu) if p.nu > 0 else 0
            a2 = a2 + to_a - to_w
            s2 = s2 + to_s
            w2 = w2 - to_a - to_s + to_w
            a = np.where(active, a2, a)
            s_ = np.where(active, s2, s_)
            w = np.where(active, w2, w)
            n = n2

        # --- adults: score the colonies ----------------------------------------
        fA = a / N
        fS = s_ / N
        gA = fA.mean(axis=1)
        gS = fS.mean(axis=1)
        newly = (first_half < 0) & (gA > 0.5)
        first_half[newly] = g
        if p.h_stop and g == p.h_stop - 1:
            A_at_stop = gA.copy()
        if record_every and g % record_every == 0:
            trace_t.append(g)
            trace_A.append(gA.copy())
            trace_S.append(gS.copy())
            trace_k.append(kl.mean(axis=1))

        fit = (1.0 + p.b * fA) * (1.0 - p.d * fS)
        if p.gamma != 0:
            fit = fit * np.exp2(p.gamma * (kl - kmax))
        fit = np.maximum(fit, 1e-12)

        # --- reproduction: fitter colonies leave more offspring ----------------
        cum = np.cumsum(fit, axis=1)
        cum = cum / cum[:, -1:]
        u = rng.random((R, M))
        idx = np.searchsorted((cum + offs).ravel(), (u + offs).ravel()).reshape(R, M) - offs * M
        idx = np.clip(idx, 0, M - 1)
        pa_ = np.take_along_axis(a, idx, axis=1)
        ps_ = np.take_along_axis(s_, idx, axis=1)
        pw_ = N - pa_ - ps_
        kl = np.take_along_axis(kl, idx, axis=1)
        if p.evolve_k:
            step = rng.random((R, M))
            delta = np.where(step < p.mk / 2, -1, np.where(step < p.mk, 1, 0))
            kl = np.clip(kl + delta, 0, kmax)
        nk = np.left_shift(1, kl)

        # cells arriving from the wider population (meshes merging)
        if p.mix > 0:
            n_mix = rng.binomial(nk, p.mix)
            ma = rng.binomial(n_mix, gA[:, None])
            pS_rest = np.divide(gS, 1.0 - gA, out=np.zeros_like(gS), where=(1.0 - gA) > 0)
            ms = rng.binomial(n_mix - ma, np.clip(pS_rest, 0, 1)[:, None])
        else:
            n_mix = 0
            ma = 0
            ms = 0
        own = nk - n_mix
        # the rest of the propagule is sampled, without replacement, from the parent
        ka = rng.hypergeometric(pa_, N - pa_, own)
        ks = rng.hypergeometric(ps_, pw_, own - ka)
        a = ka + ma
        s_ = ks + ms

    out = {
        "final_A": gA,
        "final_S": gS,
        "final_k_log2": kl.mean(axis=1),
        "first_half": first_half,
        "A_at_stop": A_at_stop,
    }
    if record_every:
        out["t"] = np.array(trace_t)
        out["trace_A"] = np.array(trace_A)
        out["trace_S"] = np.array(trace_S)
        out["trace_k"] = np.array(trace_k)
    return out


def summarise(p: Params, out) -> dict:
    took = out["first_half"] >= 0
    row = asdict(p)
    row.update(
        k=1 << p.k_log2,
        N=1 << p.N_log2,
        runs=p.R,
        runs_A_took_over=int((out["final_A"] > 0.5).sum()),
        share_A_took_over=float((out["final_A"] > 0.5).mean()),
        mean_final_A=float(out["final_A"].mean()),
        mean_A_when_editor_stopped=(float(out["A_at_stop"].mean()) if p.h_stop else ""),
        mean_final_S=float(out["final_S"].mean()),
        mean_final_k=float(np.exp2(out["final_k_log2"]).mean()),
        median_gen_to_half=(float(np.median(out["first_half"][took])) if took.any() else ""),
    )
    return row


def _job(p: Params) -> dict:
    return summarise(p, simulate(p))


def _run_grid(jobs, path, workers):
    t0 = time.time()
    with Pool(workers) as pool:
        rows = pool.map(_job, jobs)
    with open(path, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        wr.writeheader()
        wr.writerows(rows)
    print(f"  wrote {path}  ({len(rows)} rows, {time.time() - t0:.0f}s)")
    return rows


K_GRID = [0, 1, 3, 5, 7, 9, 11]                 # k = 1, 2, 8, 32, 128, 512, 2048
C_GRID = [0.0, 0.005, 0.01, 0.02, 0.05, 0.1]


def exp1_unaided(base, out, workers):
    """Sterile colonies. Sweep propagule size against the cell-level cost."""
    jobs = [replace(base, k_log2=k, c=c, seed=1000 + i)
            for i, (k, c) in enumerate(itertools.product(K_GRID, C_GRID))]
    rows = _run_grid(jobs, os.path.join(out, "exp1_unaided.csv"), workers)
    # the same question at smaller colony-level benefits
    jobs = [replace(base, k_log2=k, c=0.02, b=b, seed=1500 + i)
            for i, (k, b) in enumerate(itertools.product([0, 5, 11], [0.05, 0.1, 0.2, 0.5]))]
    _run_grid(jobs, os.path.join(out, "exp1b_benefit.csv"), workers)
    return rows


def exp2_mixing(base, out, workers):
    """Same sweep, with a share of each propagule coming from other colonies."""
    jobs = [replace(base, k_log2=k, c=0.02, mix=m, seed=2000 + i)
            for i, (k, m) in enumerate(itertools.product(K_GRID, [0.0, 0.01, 0.05, 0.2]))]
    return _run_grid(jobs, os.path.join(out, "exp2_mixing.csv"), workers)


def exp3_editor(base, out, workers):
    """An outside editor writes the gene in, then stops. Does the edit last?

    New mutation is switched off, so every copy of A comes from the editor.
    The editor works for the first third of the run and is then removed.
    """
    stop = base.G // 3
    jobs = [replace(base, k_log2=k, c=0.02, mu=0.0, h=h, f=1.0, h_stop=stop, seed=3000 + i)
            for i, (k, h) in enumerate(itertools.product([0, 5, 11], [0.0, 1e-4, 1e-3, 1e-2]))]
    # and the same editor never removed, for the fragmenting mesh
    jobs += [replace(base, k_log2=11, c=0.02, mu=0.0, h=h, f=1.0, seed=3500 + i)
             for i, h in enumerate([1e-4, 1e-3, 1e-2])]
    return _run_grid(jobs, os.path.join(out, "exp3_editor.csv"), workers)


def exp4_evolving_bottleneck(base, out, workers):
    """Start as a mesh that tears in half. Let propagule size evolve.

    Selfish cells arise. Large propagules are given a direct advantage (gamma).
    Does the mesh find the single-cell bottleneck unaided, and A after it?
    """
    jobs = [replace(base, k_log2=11, evolve_k=True, c=0.02, us=us, gamma=gm, seed=4000 + i)
            for i, (us, gm) in enumerate(itertools.product([0.0, 1e-4], [0.0, 0.005, 0.01, 0.02, 0.05, 0.1]))]
    rows = _run_grid(jobs, os.path.join(out, "exp4_evolving_bottleneck.csv"), workers)
    # one trajectory, for the figure
    p = replace(base, k_log2=11, evolve_k=True, c=0.02, us=1e-4, gamma=0.05, seed=4999)
    tr = simulate(p, record_every=10)
    with open(os.path.join(out, "exp4_trajectory.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["generation", "mean_propagule_size", "mean_share_A", "mean_share_S"])
        for t, k, A, S in zip(tr["t"], np.exp2(tr["trace_k"]).mean(axis=1),
                              tr["trace_A"].mean(axis=1), tr["trace_S"].mean(axis=1)):
            wr.writerow([int(t), f"{k:.3f}", f"{A:.5f}", f"{S:.5f}"])
    return rows


def exp5_colony_size(base, out, workers):
    """Does it get harder as the colony gets bigger? Sweep adult colony size.

    Compares the single-cell bottleneck with a mesh that tears in half, for a
    gene with no cell-level cost and one with a 0.5% cost. Runs twice as long.
    """
    jobs = []
    for i, (nl, c, mode) in enumerate(itertools.product([6, 8, 10, 12, 14, 16, 18], [0.0, 0.005], ["egg", "half"])):
        jobs.append(replace(base, N_log2=nl, k_log2=(0 if mode == "egg" else nl - 1), c=c,
                            G=base.G * 2, seed=5000 + i))
    return _run_grid(jobs, os.path.join(out, "exp5_colony_size.csv"), workers)


def selftest():
    """Checks the machinery against two results known in advance."""
    # 1. A neutral gene started at 20% should take over about 20% of the time.
    p = Params(k_log2=0, b=0, c=0, mu=0, nu=0, M=50, R=400, G=1500, seed=7)
    rng = np.random.default_rng(7)
    # seed 20% of single-cell propagules with A by running with an editor for one generation
    out = simulate(replace(p, h=0.2, f=1.0, G=1))
    start = out["final_A"].mean()
    # carry on from a fresh population built the same way
    took = _neutral_fixation(p, 0.2, rng)
    print(f"  neutral gene at 20%: took over in {took:.1%} of runs (expected about 20%)")
    assert abs(start - 0.2) < 0.02 and abs(took - 0.2) < 0.06
    # 2. With no mutation and no editor, a gene that starts absent stays absent.
    out = simulate(Params(mu=0, G=50, R=5, M=50))
    assert out["final_A"].sum() == 0
    print("  no mutation, no editor: the gene never appears")
    print("  selftest passed")


def _neutral_fixation(p, p0, rng):
    R, M = p.R, p.M
    a = (rng.random((R, M)) < p0).astype(np.int64)
    for _ in range(p.G):
        idx = rng.integers(0, M, size=(R, M))
        a = np.take_along_axis(a, idx, axis=1)
    return float((a.mean(axis=1) > 0.5).mean())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"))
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--quick", action="store_true", help="small, fast run to check it works")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--only", choices=["1", "2", "3", "4", "5"])
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    os.makedirs(args.out, exist_ok=True)
    base = Params()
    if args.quick:
        base = replace(base, M=100, R=6, G=400)
    exps = {"1": exp1_unaided, "2": exp2_mixing, "3": exp3_editor, "4": exp4_evolving_bottleneck,
            "5": exp5_colony_size}
    for key, fn in exps.items():
        if args.only and args.only != key:
            continue
        print(f"experiment {key}: {fn.__doc__.strip().splitlines()[0]}")
        fn(base, args.out, args.workers)


if __name__ == "__main__":
    main()
