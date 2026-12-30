import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

# Style: fonts, four axes, inward ticks with minor ones, thin grid
for font in ['Inconsolata', 'SourceSerif4', 'SourceSerif4-Italic']:
    font_manager.fontManager.addfont(f'fonts/{font}.ttf')
plt.rcParams.update({
    'font.family': 'Source Serif 4', 'font.size': 11,
    'mathtext.fontset': 'custom', 'mathtext.rm': 'Source Serif 4', 'mathtext.it': 'Source Serif 4:italic',
    'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
    'xtick.minor.visible': True, 'ytick.minor.visible': True,
    'axes.grid': True, 'grid.color': '#D5DAE3', 'grid.linewidth': 0.5, 'axes.axisbelow': True,
    'pdf.fonttype': 42})
BLUE, GREY, GOLD = '#173479', '#7A8394', '#B8860B'

names = {1: 'LINGO (rpop_data_1)', 2: 'JuMP (rpop_data_2)'}
optimal_risk = {1: 0.02241375, 2: 0.022634}   # from the comments in the data files
slide_risk = {1: 0.022804, 2: 0.022797}       # slide 52

# Read the results of runs.py
gaps = {1: [], 2: []}
with open('results.txt', 'r') as file:
    for line in file.readlines()[1:]:
        if not line.startswith('#'):
            row = line.split()
            gaps[int(row[0])].append(float(row[6]))
evolution = {1: [], 2: []}
with open('evolution.txt', 'r') as file:
    for line in file:
        row = line.split()
        evolution[int(row[0])].append([float(v) if v != 'None' else np.nan for v in row[2:]])

# Figure 1: best risk so far at each generation
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.8), layout='constrained')
for k, ax in zip([1, 2], axes):
    runs = 1000 * np.array(evolution[k])
    generations = range(1, runs.shape[1] + 1)
    best = runs[np.argmin(runs[:, -1])]
    ax.plot(generations, runs.mean(axis=0), color=BLUE, linestyle='-', label='Media de 10 semillas')
    ax.plot(generations, best, color=GOLD, linestyle='-.', label='Mejor semilla')
    ax.axhline(1000 * optimal_risk[k], color=GREY, linestyle='--', label='Óptimo')
    ax.set_xscale('log')
    ax.set_title(names[k], fontfamily='Inconsolata', color=BLUE, fontsize=14)
    ax.set_xlabel('Generación (escala logarítmica)')
    ax.legend(loc='upper right')
axes[0].set_ylabel(r'Mejor riesgo: varianza ($\times 10^{-3}$)')
fig.savefig('figures/evolution.pdf')

# Figure 2: gap of each seed
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.8), layout='constrained', sharey=True)
for k, ax in zip([1, 2], axes):
    ax.plot(range(1, 11), gaps[k], color=BLUE, linestyle='none', marker='o', label='Cada semilla')
    ax.axhline(np.mean(gaps[k]), color=GOLD, linestyle='-.', label='Media de 10 semillas')
    ax.axhline(100 * (slide_risk[k] / optimal_risk[k] - 1), color=GREY, linestyle='--', label='Diapositiva 52')
    ax.set_title(names[k], fontfamily='Inconsolata', color=BLUE, fontsize=14)
    ax.set_xlabel('Semilla')
    ax.set_xticks(range(1, 11))
    ax.xaxis.minorticks_off()   # there are no seeds between two integers
    ax.set_ylim(0, 9.5)
axes[0].set_ylabel('Gap frente al óptimo (%)')
axes[1].legend(loc='upper right')
fig.savefig('figures/gaps.pdf')
