"""Draw the colony-model figure from the committed result tables.

Reads   results/exp1_unaided.csv
Writes  <repo>/figures/colony-model-{light,dark}.png

Requires matplotlib.  python3 figures.py
"""
import csv
import pathlib

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent.parent / 'figures'
OUT.mkdir(exist_ok=True)

# one hue, light to dark: more runs taken over = darker
RAMP = ['#cce3fd', '#9dc8f7', '#6aabf1', '#338ced', '#2370cd', '#1757ac', '#0e3d7e']
THEMES = {
    'light': dict(surface='#ffffff', ink='#191919', ink2='#666666', zero='#f3f3f3', ramp=RAMP),
    'dark':  dict(surface='#0d1117', ink='#efefef', ink2='#9c9c9c', zero='#1a1f27', ramp=RAMP[::-1]),
}
plt.rcParams.update({'font.family': ['Helvetica Neue', 'Helvetica', 'Arial', 'DejaVu Sans'], 'font.size': 10.5})
W = 8.6

rows = list(csv.DictReader(open(HERE / 'results' / 'exp1_unaided.csv')))
ks = sorted({int(r['k']) for r in rows})
cs = sorted({float(r['c']) for r in rows})
cell = {(int(r['k']), float(r['c'])): (int(r['runs_A_took_over']), int(r['runs'])) for r in rows}
N = int(rows[0]['N'])
G = int(rows[0]['G'])
B = float(rows[0]['b'])


def draw(mode):
    t = THEMES[mode]
    cmap = LinearSegmentedColormap.from_list('seq', t['ramp'])
    fig, ax = plt.subplots(figsize=(W, 4.9))
    fig.patch.set_facecolor(t['surface'])
    ax.set_facecolor(t['surface'])
    fig.subplots_adjust(left=0.2, right=0.97, top=0.76, bottom=0.2)
    gap = 0.03
    for i, k in enumerate(ks):
        for j, c in enumerate(cs):
            won, runs = cell[(k, c)]
            share = won / runs
            col = t['zero'] if won == 0 else cmap(share)
            ax.add_patch(plt.Rectangle((i + gap, j + gap), 1 - 2 * gap, 1 - 2 * gap, color=col, linewidth=0))
            dark_cell = (share > 0.45) if mode == 'light' else (0 < share < 0.55)
            ink = '#ffffff' if (dark_cell and mode == 'light') else ('#0d1117' if (mode == 'dark' and share >= 0.55) else t['ink'])
            if won == 0:
                ink = t['ink2']
            ax.text(i + 0.5, j + 0.5, f'{won}/{runs}', ha='center', va='center', color=ink, fontsize=10)
    ax.set_xlim(0, len(ks))
    ax.set_ylim(0, len(cs))
    ax.set_xticks([i + 0.5 for i in range(len(ks))])
    ax.set_xticklabels([f'{k:,}' for k in ks])
    ax.set_yticks([j + 0.5 for j in range(len(cs))])
    ax.set_yticklabels(['none' if c == 0 else f'{c * 100:g}%' for c in cs])
    ax.tick_params(colors=t['ink2'], length=0, labelsize=9.5)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xlabel(f'Cells in the propagule that founds each new colony   (adult colony = {N:,} cells)',
                  color=t['ink2'], fontsize=9.8, labelpad=8)
    ax.set_ylabel('Cost of the new gene\nto the cell carrying it', color=t['ink2'], fontsize=9.8, labelpad=10)
    fig.text(0.2, 0.065, '← one cell (an egg)', color=t['ink2'], fontsize=9, ha='left')
    fig.text(0.97, 0.065, 'the colony tears in half →', color=t['ink2'], fontsize=9, ha='right')
    fig.text(0.03, 0.955, 'A costly new gene takes over a sterile colony only if it reproduces through a few cells',
             color=t['ink'], fontsize=12.6, fontweight='bold', va='top')
    fig.text(0.03, 0.895,
             f'Simulated. Runs, out of {cell[(ks[0], cs[0])][1]}, in which the new gene took over within {G:,} colony generations. '
             f'No microbes in the model.\nA colony made entirely of carriers leaves {B * 100:g}% more offspring.',
             color=t['ink2'], fontsize=9.8, va='top', linespacing=1.45)
    fig.savefig(OUT / f'colony-model-{mode}.png', dpi=200, facecolor=t['surface'])
    plt.close(fig)


for m in THEMES:
    draw(m)
print('wrote', OUT / 'colony-model-light.png', 'and -dark.png')
