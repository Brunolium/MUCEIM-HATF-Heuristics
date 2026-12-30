import matplotlib.pyplot as plt
from matplotlib import font_manager
from pop import read_portef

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


# Published frontier (portef) and ours (HiGHS): risk on x, return on y
def plot_frontier(ax, k):
    for filename, color, style, width, label in [
            (f'portef{k}.txt', '#7A8394', '-', 3.5, f'portef{k} (OR-Library)'),
            (f'frontier{k}.txt', '#173479', '--', 1.5, 'HiGHS (200 puntos)')]:
        points = read_portef(filename)
        ax.plot([1000 * risk for R, risk in points], [100 * R for R, risk in points],
                color=color, linestyle=style, linewidth=width, label=label)
    ax.set_title(f'port{k}', fontfamily='Inconsolata', color='#173479', fontsize=14)


XLABEL = r'Riesgo: varianza ($\times 10^{-3}$)'
YLABEL = 'Rendimiento esperado (%)'

# One figure per instance
for k in range(1, 6):
    fig, ax = plt.subplots(figsize=(6, 4), layout='constrained')
    plot_frontier(ax, k)
    ax.set_xlabel(XLABEL)
    ax.set_ylabel(YLABEL)
    ax.legend(loc='lower right')
    fig.savefig(f'figures/frontier{k}.pdf')
    plt.close(fig)

# The five instances together, with the legend in the sixth cell
fig, axes = plt.subplots(2, 3, figsize=(7.5, 5), layout='constrained')
for k, ax in enumerate(axes.flat[:5], start=1):
    plot_frontier(ax, k)
lines = axes[0, 0].get_lines()
axes[1, 2].axis('off')
axes[1, 2].legend(lines, ['portef (OR-Library)', 'HiGHS (200 puntos)'], loc='center')
fig.supxlabel(XLABEL, fontsize=11)
fig.supylabel(YLABEL, fontsize=11)
fig.savefig('figures/frontiers.pdf')
