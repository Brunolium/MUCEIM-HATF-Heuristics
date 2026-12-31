""" Figures of the 02b (25) activity: reads results.csv and saves the PDF files in figures/ """
# New file [D5]. It replaces plot_map from vrp_visualization.py in the figures of the paper.

import csv
import math
import os
import statistics
import matplotlib.pyplot as plt
from cws_heuristic import instances, readNodes, createSavingsList, cws

BLUE, GREY, OCHRE, TEXT, GRID = '#173479', '#7A8394', '#B8860B', '#14181F', '#D5DAE3'

plt.rcParams.update({
    'font.family': ['Inconsolata', 'DejaVu Sans Mono'], 'font.size': 10, 'mathtext.fontset': 'stix',
    'text.color': TEXT, 'axes.labelcolor': TEXT, 'axes.edgecolor': TEXT, 'axes.linewidth': 0.8,
    'xtick.color': TEXT, 'ytick.color': TEXT, 'xtick.direction': 'in', 'ytick.direction': 'in',
    'xtick.top': True, 'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True,
    'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': 0.5, 'axes.axisbelow': True,
    'legend.fancybox': False, 'legend.framealpha': 1, 'legend.edgecolor': TEXT, 'patch.linewidth': 0.6,
    'legend.fontsize': 9, 'lines.linewidth': 1.4, 'pdf.fonttype': 42,
    'savefig.bbox': 'tight', 'savefig.pad_inches': 0.04})

os.makedirs('figures', exist_ok=True)


def save(name):
    plt.savefig(f'figures/{name}.pdf')
    plt.close()


def instanceAxis(ax):  # one position per instance, with vertical labels
    ax.set_xticks(range(len(names)), names, rotation=90, fontsize=9)
    ax.tick_params(axis='x', which='minor', bottom=False, top=False)
    ax.set_xlim(-0.7, len(names) - 0.3)
    ax.set_xlabel('Instancia')


with open('results.csv') as f:
    rows = list(csv.DictReader(f))
clase = [r for r in rows if r['tieOrder'] == 'class']
inver = [r for r in rows if r['tieOrder'] == 'reversed']
names = [r['instance'] for r in clase]
pos = range(len(names))


white = {'facecolor': 'white', 'edgecolor': 'none', 'pad': 0.8}  # keeps grid lines away from the text


def column(data, key):
    return [float(r[key]) for r in data]


""" FIGURE 1: ROUTES OF THE CWS SOLUTION FOR A-n80-k10 """
nodes = readNodes('A-n80-k10')
sol = cws(nodes, createSavingsList(nodes), instances['A-n80-k10'])
fig, ax = plt.subplots(figsize=(6.3, 4.6))
styles = [(c, s) for s in ['-', '--', ':', '-.'] for c in [BLUE, OCHRE, GREY]]
for k, route in enumerate(sol.routes):
    seq = [nodes[0]] + [edge.end for edge in route.edges]
    color, style = styles[k]
    ax.plot([n.x for n in seq], [n.y for n in seq], color=color, linestyle=style, marker='o', markersize=3,
            label=f'R{k + 1:<2d} {route.demand:4.0f} {route.cost:7.2f}'.replace('.', ','))
ax.plot(0, 0, 's', color=TEXT, markersize=7, label='Depósito', linestyle='none')
ax.set(xlabel='x (unidades de distancia)', ylabel='y (unidades de distancia)', aspect='equal')
ax.legend(title='       Ruta carga  coste', title_fontsize=9, alignment='left', loc='center left',
          bbox_to_anchor=(1.02, 0.5), handlelength=2.6)
save('fig1_rutas_A-n80-k10')

""" FIGURE 2: GAP WITH RESPECT TO THE CWS COLUMN OF THE JORS TABLE """
fig, ax = plt.subplots(figsize=(6.6, 3.3))
gap = column(clase, 'gapJORS')
ax.axhline(0, color=TEXT, linewidth=0.8)
ax.vlines(pos, 0, gap, color=BLUE, linewidth=1.4)
ax.plot(pos, gap, 'o', color=BLUE, markersize=5, label='Orden de clase (27 de 33 coinciden)')
ax.plot(pos, column(inver, 'gapJORS'), 'D', color=OCHRE, markersize=6.5, markerfacecolor='none',
        label='Empates invertidos (33 de 33)')
for k, g in enumerate(gap):
    if abs(g) > 0.02:
        ax.annotate(f'{g:.2f}'.replace('.', ',').replace('-', '\N{MINUS SIGN}'), (k, g), ha='center', fontsize=9,
                    xytext=(0, 7 if g > 0 else -15), textcoords='offset points', bbox=white)
instanceAxis(ax)
ax.set(ylabel='Gap frente a JORS (%)', ylim=(-2.3, 2.9))
ax.legend(loc='upper left')
save('fig2_gap_jors')

""" FIGURE 3: GAP WITH RESPECT TO THE BEST-KNOWN SOLUTION """
fig, ax = plt.subplots(figsize=(6.6, 3.3))
gap = column(clase, 'gapBKS')
jors = [100 * (float(r['cwsJORS']) - float(r['bks'])) / float(r['bks']) for r in clase]
mean = statistics.mean(gap)
ax.bar(pos, gap, width=0.62, color=BLUE, label='CWS, orden de clase')
ax.plot(pos, jors, 'D', color=OCHRE, markersize=4.5, markerfacecolor='white', markeredgewidth=1.2,
        label='CWS en la tabla JORS')
ax.axhline(0, color=TEXT, linewidth=0.8)
ax.axhline(mean, color=GREY, linestyle='--', label=f'Media, orden de clase ({mean:.2f} %)'.replace('.', ','))
instanceAxis(ax)
ax.set(ylabel='Gap frente a la BKS (%)', ylim=(-3, 22))
ax.legend(loc='upper left', ncols=2)
save('fig3_gap_bks')

""" FIGURE 4: COMPUTING TIME VERSUS NUMBER OF NODES """
fig, ax = plt.subplots(figsize=(6.3, 3.4))
n, t = column(clase, 'nodes'), column(clase, 'timeMs')
error = [[m - q for m, q in zip(t, column(clase, 'timeQ1'))], [q - m for m, q in zip(t, column(clase, 'timeQ3'))]]
b, a = statistics.linear_regression([math.log(v) for v in n], [math.log(v) for v in t])
grid = range(20, 141)
ax.errorbar(n, t, yerr=error, fmt='o', color=BLUE, markersize=4, elinewidth=0.9, capsize=2.5,
            label='Mediana y cuartiles de 10 repeticiones')
ax.plot(grid, [math.exp(a) * v ** b for v in grid], '--', color=OCHRE,
        label=f'Ajuste: tiempo proporcional a $n^{{{b:.2f}}}$'.replace('.', '{,}'))
ax.set(xscale='log', yscale='log', xlabel='Nodos de la instancia, $n$ (con el depósito)', ylabel='Tiempo de CWS (ms)',
       xlim=(19, 155))
ax.set_xticks([20, 30, 50, 70, 100, 135], ['20', '30', '50', '70', '100', '135'])
ax.set_xticks([25, 40, 60, 80, 90, 120], [], minor=True)
ax.set_yticks([0.1, 1, 10, 100], ['0,1', '1', '10', '100'])
ax.legend(loc='upper left')
save('fig4_tiempo')

""" FIGURE 5: DECISIVE TIE IN THE NETWORK WITH 76 NODES """
nodes = readNodes('E-n76-k10')
depot, c1, c62, c63 = nodes[0], nodes[1], nodes[62], nodes[63]
fig, ax = plt.subplots(figsize=(6.3, 4.6))
ax.plot([-37, 9], [-37, 9], ':', color=GREY, linewidth=1.1, label='Eje de simetría')
ax.plot([v.x for v in nodes[1:]], [v.y for v in nodes[1:]], 'o', color=GREY, markersize=4, label='Otros clientes')
for k, v in enumerate([c62, c63, c1]):
    ax.plot([0, v.x], [0, v.y], '-', color=TEXT, linewidth=0.7, label='Tramos al depósito' if k == 0 else None)
ax.plot([c1.x, c62.x], [c1.y, c62.y], '-', color=BLUE, linewidth=2.4, label='(1, 62): acepta el orden de clase')
ax.plot([c1.x, c63.x], [c1.y, c63.y], '--', color=OCHRE, linewidth=2.4, label='(1, 63): acepta el invertido')
ax.plot([c1.x, c62.x, c63.x], [c1.y, c62.y, c63.y], 'o', color=TEXT, markersize=6)
ax.plot(0, 0, 's', color=TEXT, markersize=8)
for v, dx, dy, ha in [(c1, 3, -15, 'center'), (c62, 8, -10, 'left'), (c63, -8, 5, 'right')]:
    ax.annotate(f'{v.ID}', (v.x, v.y), xytext=(dx, dy), textcoords='offset points', ha=ha, fontsize=11)
for u, v, w, dx, dy in [(depot, c1, 0.65, 0, 0), (depot, c62, 0.45, 0, 0), (depot, c63, 0.45, 0, 0),
                        (c1, c62, 0.5, 0, -1.9), (c1, c63, 0.5, -3, 0)]:  # length of each edge
    ax.text(u.x + w * (v.x - u.x) + dx, u.y + w * (v.y - u.y) + dy, ha='center', va='center', fontsize=9,
            s=f'{math.dist((u.x, u.y), (v.x, v.y)):.2f}'.replace('.', ','), bbox=white)
ax.annotate('Depósito', (0, 0), xytext=(-9, 6), textcoords='offset points', ha='right')
ax.set(xlabel='x (unidades de distancia)', ylabel='y (unidades de distancia)', aspect='equal', xlim=(-37, 9), ylim=(-37, 9))
ax.legend(loc='center left', bbox_to_anchor=(1.02, 0.5))
save('fig5_empate')
