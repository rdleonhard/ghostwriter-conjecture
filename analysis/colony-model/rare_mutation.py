#!/usr/bin/env python3
"""
The single-cell case, with a rare mutation and with cancer.

Added 22 December 2026 at the author's request. The earlier runs gave every cell
division a 1 in 100,000 chance of gaining a gene that helps the whole colony.
The author's objection is that this supply was assumed, and that the true chance
is far smaller. This script keeps the same model (colony_model.py), restricts it
to a colony that regrows from ONE cell, and asks:

  part A  how the wait for the gene grows as the mutation is made rarer
  part B  what selfish ("cancer") cells arising in every body do to it

Same cell types, growth, scoring and reproduction as colony_model.simulate with
k = 1. Two things are added: the run stops once the gene has taken over in every
replicate, and a colony can be made to die outright when more than a set share of
its cells are selfish.

    python3 rare_mutation.py            # full run
    python3 rare_mutation.py --quick    # check it works
Requires numpy.
"""
from __future__ import annotations
import argparse, csv, os, time
from dataclasses import dataclass, asdict
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


@dataclass(frozen=True)
class P:
    NL: int = 12          # colony grows to 2**NL cells from one cell
    M: int = 300          # colonies
    R: int = 20           # replicate populations
    G: int = 3000         # most generations to wait
    b: float = 0.5        # benefit to a colony made entirely of carriers
    c: float = 0.02       # cost to the cell that carries the gene
    mu: float = 1e-5      # chance per cell division of gaining the gene
    us: float = 0.0       # chance per cell division of turning selfish
    s: float = 0.1        # how much faster a selfish cell divides
    d: float = 1.0        # a colony made entirely of selfish cells leaves 1 - d offspring
    lethal: float = 0.0   # if > 0, a colony dies when its selfish share exceeds this
    seed: int = 1
    label: str = ""


def simulate(p: P):
    rng = np.random.default_rng(p.seed)
    R, M, NL = p.R, p.M, p.NL
    N = 1 << NL
    nu = 10 * p.mu                       # losing the gene is ten times easier than gaining it
    fa0 = np.zeros((R, M), dtype=np.int64)   # founder cell carries the gene
    fs0 = np.zeros((R, M), dtype=np.int64)   # founder cell is selfish
    first = np.full(R, -1, dtype=np.int64)
    dead = np.zeros(R, dtype=bool)       # every colony died in the same generation
    offs = np.arange(R)[:, None]
    meanS = np.zeros(R)
    g = 0
    for g in range(p.G):
        a = fa0.copy(); s_ = fs0.copy(); w = 1 - a - s_
        n = np.ones((R, M), dtype=np.int64)
        for _ in range(NL):
            n2 = n * 2
            fa = a * (1.0 - p.c); fs = s_ * (1.0 + p.s)
            a2 = rng.binomial(n2, fa / (fa + fs + w))
            rest = n2 - a2
            ps = np.divide(fs, fs + w, out=np.zeros_like(fs), where=(fs + w) > 0)
            s2 = rng.binomial(rest, ps)
            w2 = rest - s2
            to_a = rng.binomial(w2, p.mu) if p.mu > 0 else 0
            to_s = rng.binomial(w2 - to_a, p.us) if p.us > 0 else 0
            to_w = rng.binomial(a2, nu) if nu > 0 else 0
            a = a2 + to_a - to_w; s_ = s2 + to_s; w = w2 - to_a - to_s + to_w
            n = n2
        fA = a / N; fS = s_ / N
        gA = fA.mean(axis=1); meanS = fS.mean(axis=1)
        newly = (first < 0) & (gA > 0.5)
        first[newly] = g
        if (first >= 0).all():
            break
        fit = (1.0 + p.b * fA) * np.maximum(1.0 - p.d * fS, 0.0)
        if p.lethal > 0:
            fit = np.where(fS > p.lethal, 0.0, fit)
        allzero = fit.sum(axis=1) <= 0
        dead |= allzero
        fit = np.where(allzero[:, None], 1.0, fit)   # keep the arithmetic defined; the replicate is flagged
        cum = np.cumsum(fit, axis=1); cum = cum / cum[:, -1:]
        u = rng.random((R, M))
        idx = np.searchsorted((cum + offs).ravel(), (u + offs).ravel()).reshape(R, M) - offs * M
        idx = np.clip(idx, 0, M - 1)
        pa = np.take_along_axis(a, idx, axis=1); ps_ = np.take_along_axis(s_, idx, axis=1)
        pick = rng.random((R, M)) * N            # one cell drawn at random from the parent
        fa0 = (pick < pa).astype(np.int64)
        fs0 = ((pick >= pa) & (pick < pa + ps_)).astype(np.int64)
    took = (first >= 0) & ~dead      # a population in which every colony died has no takeover
    row = asdict(p)
    row.update(cells=N, runs=R, took_over=int(took.sum()),
               median_generations=(float(np.median(first[took])) if took.any() else ""),
               slowest_run=(int(first[took].max()) if took.any() else ""),
               generations_run=g + 1,
               runs_where_every_colony_died=int(dead.sum()),
               mean_selfish_share=float(meanS.mean()))
    return row


def _write(path, rows):
    keys = list(rows[0].keys())
    with open(path, "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=keys); wr.writeheader(); wr.writerows(rows)


def jobs(quick):
    A, B = [], []
    seed = 22000
    mus = [1e-4, 1e-5, 1e-6] if quick else [1e-4, 1e-5, 1e-6, 1e-7, 1e-8]
    for b in (0.5, 0.05):
        for mu in mus:
            if b == 0.05 and mu < 1e-7: continue
            for M in (300, 3000):
                if M == 3000 and (mu > 1e-6 or b == 0.05): continue
                expect = 1.0 / (M * 12 * mu * (0.5 if b == 0.5 else 0.08))
                seed += 1
                A.append(P(M=M, b=b, mu=mu, G=int(max(2000, 12 * expect)), R=(6 if quick else 20), seed=seed, label="A"))
    for s in (0.1, 1.0):
        for us in ([0.0, 1e-4] if quick else [0.0, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2]):
            for lethal in (0.0, 0.01):
                seed += 1
                B.append(P(mu=1e-5, us=us, s=s, lethal=lethal, G=4000, R=(6 if quick else 20), seed=seed, label="B"))
    return A, B


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    A, B = jobs(a.quick)
    t0 = time.time()
    with Pool(a.workers) as pool:
        rows = pool.map(simulate, sorted(A + B, key=lambda p: -p.G), chunksize=1)
    ra = sorted([r for r in rows if r["label"] == "A"], key=lambda r: (-r["b"], r["M"], -r["mu"]))
    rb = sorted([r for r in rows if r["label"] == "B"], key=lambda r: (r["s"], r["lethal"], r["us"]))
    sfx = "_quick" if a.quick else ""
    _write(os.path.join(a.out, f"egg1_rare_mutation{sfx}.csv"), ra)
    _write(os.path.join(a.out, f"egg2_cancer{sfx}.csv"), rb)
    print(f"done in {time.time()-t0:.0f}s")
    print("A: benefit, colonies, chance per division -> took over, median generations, predicted 1/(M*12*mu*P)")
    for r in ra:
        print(f"  b={r['b']:<5} M={r['M']:<5} mu={r['mu']:<7g} {r['took_over']:>2}/{r['runs']}  median {r['median_generations']}  (ran {r['generations_run']})")
    print("B: selfish speed, lethal share, chance of turning selfish -> took over, median, all-died runs, selfish share")
    for r in rb:
        print(f"  s={r['s']:<4} lethal={r['lethal']:<5} us={r['us']:<7g} {r['took_over']:>2}/{r['runs']}  median {r['median_generations']}  died {r['runs_where_every_colony_died']}  selfish {r['mean_selfish_share']:.4f}")


if __name__ == "__main__":
    main()
