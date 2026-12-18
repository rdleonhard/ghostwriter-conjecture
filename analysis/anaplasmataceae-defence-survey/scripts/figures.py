"""Draw the README figures from the per-genome tables in this directory.

Reads   ../results_per_genome.tsv, ../mobile_per_genome.tsv, ../cas3_hits.tsv
Writes  <repo>/figures/{argument,defence,mobile,cas3}-{light,dark}.png

Requires matplotlib and pandas.  python3 scripts/figures.py
"""
import math, pathlib, random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent.parent
OUT = HERE.parent.parent / 'figures'
OUT.mkdir(exist_ok=True)

THEMES = {
    'light': dict(surface='#ffffff', ink='#191919', ink2='#666666', grid='#e7e7e7', axis='#c2c2c2',
                  accent='#257de0', mute='#b9b9b9'),
    'dark':  dict(surface='#0d1117', ink='#efefef', ink2='#9c9c9c', grid='#262b33', axis='#474c55',
                  accent='#338ced', mute='#5d626b'),
}
plt.rcParams.update({'font.family': ['Helvetica Neue', 'Helvetica', 'Arial', 'DejaVu Sans'], 'font.size': 10.5})
W = 8.6  # inches; README column is ~860 px, so 1 in ~ 100 px on screen

res = pd.read_csv(HERE / 'results_per_genome.tsv', sep='\t')
mob = pd.read_csv(HERE / 'mobile_per_genome.tsv', sep='\t')
cas = pd.read_csv(HERE / 'cas3_hits.tsv', sep='\t')
for d in (res, mob, cas):
    d['genus'] = d['genus'].replace({'Rickettsia(cmp)': 'Rickettsia', 'CONTROL+': 'Controls'})


def base(fig, ax, t):
    fig.patch.set_facecolor(t['surface'])
    for a in (ax if isinstance(ax, (list, tuple)) else [ax]):
        a.set_facecolor(t['surface'])
        for s in ('top', 'right', 'left'):
            a.spines[s].set_visible(False)
        a.spines['bottom'].set_color(t['axis'])
        a.tick_params(colors=t['ink2'], length=0, labelsize=9.5)
        a.xaxis.grid(True, color=t['grid'], linewidth=0.8)
        a.set_axisbelow(True)


def titles(fig, t, title, sub, top=0.955, x=0.03):
    fig.text(x, top, title, color=t['ink'], fontsize=13.5, fontweight='bold', va='top')
    fig.text(x, top - 0.075 * 3.2 / fig.get_figheight(), sub, color=t['ink2'], fontsize=10, va='top')


def bars(ax, y, vals, colors, h=0.46):
    """Thin horizontal bars from a single baseline."""
    for yi, v, c in zip(y, vals, colors):
        if v > 0:
            ax.barh(yi, v, height=h, color=c, linewidth=0, zorder=3)


def defence(mode):
    t = THEMES[mode]
    groups = [('Controls', 'Free-living controls'), ('Rickettsia', 'Rickettsia'), ('Wolbachia', 'Wolbachia'),
              ('Anaplasma', 'Anaplasma'), ('Ehrlichia', 'Ehrlichia')]
    rows = []
    for g, label in groups:
        s = res[res.genus == g]
        rows.append((label, len(s), s.n_systems.mean(), int((s.n_cas > 0).sum())))
    fig, ax = plt.subplots(figsize=(W, 3.5))
    fig.subplots_adjust(left=0.36, right=0.955, top=0.74, bottom=0.16)
    base(fig, ax, t)
    ax.set_xlim(0, 9)
    y = list(range(len(rows)))[::-1]
    vals = [r[2] for r in rows]
    cols = [t['accent'] if r[0] == 'Wolbachia' else t['mute'] for r in rows]
    bars(ax, y, vals, cols)
    for yi, (label, n, v, ncas) in zip(y, rows):
        ax.text(v + 0.12, yi, '0' if v == 0 else f'{v:.2f}' if v < 1 else f'{v:.1f}', va='center', color=t['ink'], fontsize=10)
        style = 'italic' if label[0] in 'RWAE' else 'normal'
        ax.text(-0.25, yi + 0.13, label, ha='right', va='center', color=t['ink'], fontsize=10.5, style=style,
                fontweight='bold' if label == 'Wolbachia' else 'normal')
        ax.text(-0.25, yi - 0.22, f'{n} genomes · CRISPR-Cas in {ncas}', ha='right', va='center',
                color=t['ink2'], fontsize=8.8)
    ax.set_yticks([])
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_xlabel('Complete defence systems per genome (mean)', color=t['ink2'], fontsize=9.5, labelpad=6)
    titles(fig, t, 'Almost no anti-phage immunity, and no CRISPR-Cas at all',
           'Systems called by DefenseFinder 3.0.0 across 790 RefSeq proteomes. Controls recover their known CRISPR-Cas loci.')
    fig.savefig(OUT / f'defence-{mode}.png', dpi=200, facecolor=t['surface'])
    plt.close(fig)


def mobile(mode):
    t = THEMES[mode]
    cats = [('integrase_recombinase', 'Phage integrase /\nrecombinase'), ('transposase_IS', 'Transposase /\nIS element'),
            ('reverse_transcriptase', 'Reverse\ntranscriptase'), ('phage_structural', 'Phage\nstructural'),
            ('ankyrin_repeat', 'Ankyrin\nrepeat')]
    mob['grp'] = mob['genus'].replace({'Anaplasma': 'Anaplasma + Ehrlichia', 'Ehrlichia': 'Anaplasma + Ehrlichia'})
    groups = ['Wolbachia', 'Rickettsia', 'Anaplasma + Ehrlichia', 'Controls']
    labels = {'Controls': 'Free-living controls'}
    fig, axes = plt.subplots(1, len(cats), figsize=(W, 3.5), sharey=True)
    fig.subplots_adjust(left=0.245, right=0.985, top=0.63, bottom=0.14, wspace=0.16)
    base(fig, list(axes), t)
    y = list(range(len(groups)))[::-1]
    for ax, (col, name) in zip(axes, cats):
        ax.set_xlim(0, 52)
        ax.set_xticks([0, 20, 40])
        vals = [mob[mob.grp == g][col].mean() for g in groups]
        bars(ax, y, vals, [t['accent'] if g == 'Wolbachia' else t['mute'] for g in groups])
        for yi, v in zip(y, vals):
            ax.text(v + 1.4, yi, f'{v:.1f}' if v else '0', va='center', color=t['ink'], fontsize=9.5)
        ax.set_title(name, color=t['ink'], fontsize=9.8, loc='left', pad=8, linespacing=1.25)
        ax.set_yticks([])
        ax.set_ylim(-0.6, len(groups) - 0.4)
    a0 = axes[0]
    for yi, g in zip(y, groups):
        n = int((mob.grp == g).sum())
        a0.text(-3, yi + 0.13, labels.get(g, g), ha='right', va='center', color=t['ink'], fontsize=10.5,
                style='normal' if g == 'Controls' else 'italic', fontweight='bold' if g == 'Wolbachia' else 'normal')
        a0.text(-3, yi - 0.22, f'{n} genomes', ha='right', va='center', color=t['ink2'], fontsize=8.8)
    fig.text(0.615, 0.035, 'Annotated protein products per genome (mean)', ha='center', color=t['ink2'], fontsize=9.5)
    titles(fig, t, 'The same genomes are rich in DNA-handling machinery',
           'Keyword census of RefSeq product annotations. Candidate inventory, not validated domain calls; includes pseudogenes.')
    fig.savefig(OUT / f'mobile-{mode}.png', dpi=200, facecolor=t['surface'])
    plt.close(fig)


def cas3(mode):
    t = THEMES[mode]
    c = cas[cas.gene_name == 'cas3_I_2'].copy()
    c['s'] = c.i_eval.apply(lambda e: -math.log10(e))
    w, k = c[c.genus == 'Wolbachia'], c[c.genus == 'Controls']
    fig, ax = plt.subplots(figsize=(W, 3.1))
    fig.subplots_adjust(left=0.345, right=0.965, top=0.70, bottom=0.215)
    base(fig, ax, t)
    rnd = random.Random(7)
    ax.scatter(w.s, [1 + rnd.uniform(-0.24, 0.24) for _ in range(len(w))], s=26, color=t['accent'],
               edgecolors=t['surface'], linewidths=0.6, zorder=3)
    ax.scatter(k.s, [0] * len(k), s=52, color=t['mute'], edgecolors=t['surface'], linewidths=1.2, zorder=3)
    ax.text(w.s.max() + 5, 1, f'all {len(w)} hits: {w.i_eval.max():.1e} to {w.i_eval.min():.1e}'.replace('e-', 'e−'),
            va='center', color=t['ink'], fontsize=9.8)
    best = k.loc[k.s.idxmax()]
    ax.text(best.s + 3, 0.3, f'E. coli K-12 type I-E cas3: {best.i_eval:.1e}'.replace('e-', 'e−'), ha='right',
            va='bottom', color=t['ink'], fontsize=9.8)
    rest = k[k.s < best.s]
    ax.text(rest.s.max() + 5, 0, f'Streptococcus type I-C cas3 ({len(rest)} genomes)', va='center', color=t['ink'],
            fontsize=9.8)
    for yi, name, sub, it in [(1, 'Wolbachia', f'{w.acc.nunique()} genomes · no system called', True),
                              (0, 'Positive controls', f'{k.acc.nunique()} genomes · inside called CRISPR-Cas loci', False)]:
        ax.text(-6, yi + 0.13, name, ha='right', va='center', color=t['ink'], fontsize=10.5,
                style='italic' if it else 'normal', fontweight='bold' if it else 'normal')
        ax.text(-6, yi - 0.2, sub, ha='right', va='center', color=t['ink2'], fontsize=8.8)
    ax.set_xlim(0, 160)
    ax.set_ylim(-0.6, 1.6)
    ax.set_yticks([])
    ticks = [0, 40, 80, 120, 160]
    ax.set_xticks(ticks)
    ax.set_xticklabels(['1'] + [f'1e−{v}' for v in ticks[1:]])
    ax.set_xlabel('Match to the cas3 profile (HMMER i-E-value, log scale; stronger to the right)', color=t['ink2'],
                  fontsize=9.5, labelpad=6)
    titles(fig, t, 'The one recurring "cas" hit is a weak, uniform match',
           'Raw cas3_I_2 profile hits. Scores this weak and this uniform point to a conserved helicase, not decayed cas3 genes.')
    fig.savefig(OUT / f'cas3-{mode}.png', dpi=200, facecolor=t['surface'])
    plt.close(fig)


def ladder(mode):
    """The argument's links with their evidentiary status (paper, section 2). Not data: a diagram."""
    from matplotlib.patches import FancyBboxPatch
    t = THEMES[mode]
    status = {'supported': ('#1a7f37', '#3fb950'), 'documented': ('#257de0', '#338ced'),
              'split': ('#bf8700', '#d29922'), 'unobserved': ('#8c959f', '#6e7681')}
    cards = [('LINK 1', 'Prokaryotes write,\nedit and target\nDNA', 'Strongly\nsupported', 'supported'),
             ('2a', 'Sequence\ncrosses into\nhost genomes', 'Documented,\nusually inert', 'documented'),
             ('2b', 'A dedicated\napparatus\ninstalls it', 'Documented,\nin plants', 'documented'),
             ('2c', 'Installation\nis addressed', 'Split\n(see table)', 'split'),
             ('2d', 'Sequence is\nmanufactured\nfor the job', 'Unobserved\nanywhere', 'unobserved'),
             ('LINK 3', 'Crossing is\ndirected and\nbuilds adaptive\nstructure', 'Unobserved:\nopen frontier', 'unobserved')]
    fig = plt.figure(figsize=(W, 3.0))
    ax = fig.add_axes([0, 0, 1, 1])
    fig.patch.set_facecolor(t['surface']); ax.set_facecolor(t['surface']); ax.axis('off')
    ax.set_xlim(0, 100); ax.set_ylim(0, 35)
    n, m, gap = len(cards), 1.8, 2.3
    w = (100 - 2 * m - gap * (n - 1)) / n
    y0, h = 3.0, 23.5
    for i, (tag, prop, stat, key) in enumerate(cards):
        x = m + i * (w + gap)
        c = status[key][0 if mode == 'light' else 1]
        ax.add_patch(FancyBboxPatch((x, y0), w, h, boxstyle='round,pad=0,rounding_size=0.9', linewidth=1,
                                    edgecolor=t['axis'], facecolor=t['surface'], zorder=2))
        ax.add_patch(FancyBboxPatch((x, y0 + h - 1.1), w, 1.1, boxstyle='round,pad=0,rounding_size=0.5', linewidth=0,
                                    facecolor=c, zorder=3))
        ax.text(x + 1.1, y0 + h - 3.3, tag, color=t['ink2'], fontsize=8.6, fontweight='bold', va='center')
        ax.text(x + 1.1, y0 + h - 5.4, prop, color=t['ink'], fontsize=9.2, va='top', linespacing=1.3)
        ax.scatter([x + 1.75], [y0 + 4.05], s=42, color=c, zorder=4)
        ax.text(x + 3.2, y0 + 4.9, stat, color=t['ink'], fontsize=8.5, va='top', linespacing=1.25, fontweight='bold')
        if i < n - 1:
            ax.annotate('', xy=(x + w + gap - 0.25, y0 + h / 2), xytext=(x + w + 0.25, y0 + h / 2),
                        arrowprops=dict(arrowstyle='-|>', color=t['ink2'], lw=1, mutation_scale=9))
    xa, xb = m + (w + gap), m + 4 * (w + gap) + w
    ax.plot([xa, xa, xb, xb], [y0 + h + 1.4, y0 + h + 2.6, y0 + h + 2.6, y0 + h + 1.4], color=t['axis'], lw=1)
    ax.text((xa + xb) / 2, y0 + h + 3.5, 'LINK 2: material crosses into hosts', color=t['ink2'], fontsize=8.6,
            fontweight='bold', ha='center', va='bottom')
    fig.savefig(OUT / f'argument-{mode}.png', dpi=200, facecolor=t['surface'])
    plt.close(fig)


def conjecture(mode):
    """The conjecture as four steps and a result, each with its status (README). Not data: a diagram."""
    from matplotlib.patches import FancyBboxPatch
    t = THEMES[mode]
    status = {'documented': ('#257de0', '#338ced'), 'split': ('#bf8700', '#d29922'), 'unobserved': ('#8c959f', '#6e7681')}
    cards = [('STEP 1', 'Get in', 'The bacterium lives\nin the egg and\nreaches germline\nnuclei', 'Documented', 'documented'),
             ('STEP 2', 'Collect', 'Its phage keeps\na library of\nuseful sequence', 'Parts documented,\nfunction untested', 'split'),
             ('STEP 3', 'Write', 'It makes new DNA\nand places it in the\nhost germline', 'Unobserved', 'unobserved'),
             ('STEP 4', 'Keep what works', 'Mother-only\ninheritance keeps\nedits that help\ndaughters', 'Unobserved', 'unobserved'),
             ('RESULT', "The mother's side", 'Big innovations\narrive through the\nmaternal line\nabove chance', 'Never measured', 'unobserved')]
    fig = plt.figure(figsize=(W, 2.78))
    ax = fig.add_axes([0, 0, 1, 1])
    fig.patch.set_facecolor(t['surface']); ax.set_facecolor(t['surface']); ax.axis('off')
    ax.set_xlim(0, 100); ax.set_ylim(0, 32.3)
    n, m, gap = len(cards), 1.8, 2.6
    w = (100 - 2 * m - gap * (n - 1)) / n
    y0, h = 2.2, 27.6
    for i, (tag, head, body, stat, key) in enumerate(cards):
        x = m + i * (w + gap)
        c = status[key][0 if mode == 'light' else 1]
        ax.add_patch(FancyBboxPatch((x, y0), w, h, boxstyle='round,pad=0,rounding_size=0.9', linewidth=1,
                                    edgecolor=t['axis'], facecolor=t['surface'], zorder=2))
        ax.add_patch(FancyBboxPatch((x, y0 + h - 1.1), w, 1.1, boxstyle='round,pad=0,rounding_size=0.5', linewidth=0,
                                    facecolor=c, zorder=3))
        ax.text(x + 1.3, y0 + h - 3.5, tag, color=t['ink2'], fontsize=8.6, fontweight='bold', va='center')
        ax.text(x + 1.3, y0 + h - 6.7, head, color=t['ink'], fontsize=10.6, fontweight='bold', va='center')
        ax.text(x + 1.3, y0 + h - 9.2, body, color=t['ink'], fontsize=9.2, va='top', linespacing=1.32)
        two = '\n' in stat
        ax.scatter([x + 1.95], [y0 + (4.55 if two else 3.2)], s=42, color=c, zorder=4)
        ax.text(x + 3.5, y0 + (5.4 if two else 3.2), stat, color=t['ink'], fontsize=8.5, va='top' if two else 'center',
                linespacing=1.25, fontweight='bold')
        if i < n - 1:
            ax.annotate('', xy=(x + w + gap - 0.25, y0 + h / 2), xytext=(x + w + 0.25, y0 + h / 2),
                        arrowprops=dict(arrowstyle='-|>', color=t['ink2'], lw=1, mutation_scale=9))
    fig.savefig(OUT / f'conjecture-{mode}.png', dpi=200, facecolor=t['surface'])
    plt.close(fig)


for m in THEMES:
    defence(m); mobile(m); cas3(m); ladder(m); conjecture(m)
print('wrote', sorted(p.name for p in OUT.glob('*.png')))
