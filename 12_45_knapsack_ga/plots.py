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
title_style = {'fontfamily': 'Inconsolata', 'color': BLUE, 'fontsize': 14}

optimal_value = 1030

# Read the results of runs.py
best, average = [], []
with open('evolution.txt', 'r') as file:
    for line in file:
        row = line.split()
        (best if row[1] == 'best' else average).append([float(v) for v in row[2:]])
best, average = np.array(best), np.array(average)
generations = range(1, best.shape[1] + 1)

# Figure 1: best and average values at each generation, mean of the 30 seeds
fig, ax = plt.subplots(figsize=(6.5, 4), layout='constrained')
ax.plot(generations, best.mean(axis=0), color=BLUE, linestyle='-', label='Mejor valor (media de 30 semillas)')
ax.plot(generations, average.mean(axis=0), color=GOLD, linestyle='-.', label='Valor medio de la población (media de 30 semillas)')
ax.axhline(optimal_value, color=GREY, linestyle='--', label='Óptimo (1030)')
ax.set_title('Evolución del valor', **title_style)
ax.set_xlabel('Generación')
ax.set_ylabel('Valor de la mochila (adimensional)')
ax.set_xlim(0, 200)
ax.set_ylim(0, 1200)
ax.legend(loc='lower right')
fig.savefig('figures/evolution.pdf')

# Figure 2: number of seeds that have reached the optimum at each generation
reached = (best == optimal_value).sum(axis=0)
hits = [list(run).index(optimal_value) + 1 for run in best if optimal_value in run]
fig, ax = plt.subplots(figsize=(6.5, 4), layout='constrained')
ax.step(generations, reached, where='post', color=BLUE, linestyle='-', label='Semillas que ya han llegado a 1030')
ax.axhline(len(best), color=GREY, linestyle='--', label='Total de semillas (30)')
ax.axvline(np.mean(hits), color=GOLD, linestyle='-.', label=('Generación media de llegada (%.1f)' % np.mean(hits)).replace('.', ','))
ax.set_title('Semillas que alcanzan el óptimo', **title_style)
ax.set_xlabel('Generación')
ax.set_ylabel('Número de semillas')
ax.set_xlim(0, 200)
ax.set_ylim(0, 33)
ax.legend(loc='lower right')
fig.savefig('figures/reached.pdf')
