import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

# Style: fonts, four axes, inward ticks with minor ones, thin grid
for font in ['Inconsolata', 'SourceSerif4', 'SourceSerif4-Italic']:
    font_manager.fontManager.addfont(f'fonts/{font}.ttf')
plt.rcParams.update({
    'font.family': 'Source Serif 4', 'font.size': 11,
    'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
    'xtick.minor.visible': True, 'ytick.minor.visible': True,
    'axes.grid': True, 'grid.color': '#D5DAE3', 'grid.linewidth': 0.5, 'axes.axisbelow': True,
    'pdf.fonttype': 42})
BLUE, GREY, GOLD = '#173479', '#7A8394', '#B8860B'

# Read the results of knapsack.py, sorted by number of items
rows = []
with open('results.txt', 'r') as file:
    for line in file.readlines()[1:]:
        row = line.split()
        optimum = float(row[2])
        values = np.array(row[11].split(','), dtype=float)
        rows.append({'name': row[0].split('_')[0], 'n': int(row[1]),
                     'greedy_gap': float(row[4]), 'greedy_time': 1000 * float(row[5]),
                     'rs_gaps': 100 * (optimum - values) / optimum, 'rs_time': 1000 * float(row[10])})
rows.sort(key=lambda r: r['n'])
x = np.arange(len(rows))
labels = [f"{r['name']}\n{r['n']}" for r in rows]

# Figure 1: gap of both methods in each instance
greedy_gaps = [r['greedy_gap'] for r in rows]
means = np.array([r['rs_gaps'].mean() for r in rows])
best = np.array([r['rs_gaps'].min() for r in rows])
worst = np.array([r['rs_gaps'].max() for r in rows])
fig, ax = plt.subplots(figsize=(7.5, 3.8), layout='constrained')
ax.axhline(0, color=GREY, linestyle='--', label='Óptimo')
ax.vlines(x - 0.12, 0, greedy_gaps, color=GOLD, linestyle='-.')
ax.plot(x - 0.12, greedy_gaps, color=GOLD, linestyle='none', marker='s', label='Voraz')
ax.errorbar(x + 0.12, means, yerr=[means - best, worst - means], color=BLUE, linestyle='none',
            marker='o', capsize=3, label='Aleatoria: media, mejor y peor de 10 semillas')
ax.set_xticks(x, labels)
ax.xaxis.minorticks_off()   # there is nothing between two instances
ax.set_ylim(-1.5, 34)
ax.set_xlabel('Instancia y número de objetos')
ax.set_ylabel('Gap frente al óptimo (%)')
ax.legend(loc='upper right')
fig.savefig('figures/gaps.pdf')

# Figure 2: gap of each seed in the instances where the seeds differ
fig, axes = plt.subplots(2, 2, figsize=(7.5, 5.8), layout='constrained')
for r, ax in zip([r for r in rows if r['rs_gaps'].std() > 0], axes.flat):
    ax.plot(range(1, 11), r['rs_gaps'], color=BLUE, linestyle='none', marker='o', label='Aleatoria: cada semilla')
    ax.axhline(r['rs_gaps'].mean(), color=GREY, linestyle='--', label='Aleatoria: media')
    ax.axhline(r['greedy_gap'], color=GOLD, linestyle='-.', label='Voraz')
    ax.set_title(f"{r['name']} ({r['n']} objetos)", fontfamily='Inconsolata', color=BLUE, fontsize=14)
    ax.set_xticks(range(1, 11))
    ax.xaxis.minorticks_off()   # there are no seeds between two integers
    top = max(r['rs_gaps'].max(), r['greedy_gap'])
    ax.set_ylim(-0.06 * top, 1.1 * top)
    ax.yaxis.set_major_formatter(lambda v, _: f'{v:g}'.replace('.', ','))   # decimal comma
fig.supxlabel('Semilla', fontsize=11)
fig.supylabel('Gap frente al óptimo (%)', fontsize=11)
fig.legend(*axes[0, 0].get_legend_handles_labels(), loc='outside upper center', ncols=3)
fig.savefig('figures/seeds.pdf')

# Figure 3: mean time of both methods
fig, ax = plt.subplots(figsize=(7.5, 3.8), layout='constrained')
ax.plot(x, [r['rs_time'] for r in rows], color=BLUE, linestyle='-', marker='o', label='Aleatoria (10 000 iteraciones)')
ax.plot(x, [r['greedy_time'] for r in rows], color=GOLD, linestyle='-.', marker='s', label='Voraz')
ax.set_yscale('log')
ax.set_xticks(x, labels)
ax.xaxis.minorticks_off()
ax.set_xlabel('Instancia y número de objetos')
ax.set_ylabel('Tiempo medio (ms, escala logarítmica)')
ax.legend(loc='center right')
fig.savefig('figures/times.pdf')
