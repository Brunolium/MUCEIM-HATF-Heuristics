# Run Knapsack_GA.py (Angel A. Juan), unchanged, with seeds 1 to 30
import random
from time import perf_counter
import numpy as np
import matplotlib
matplotlib.use('Agg')   # do not open the plot windows
import matplotlib.pyplot as plt

optimal_value = 1030

with open('Knapsack_GA.py', 'r') as file:
    code = file.read()

values, times, hits = [], [], []   # hits: generation in which 1030 is reached
with open('results.txt', 'w') as table, open('evolution.txt', 'w') as evolution:
    table.write('seed value weight gap_% generation_1030 time_s\n')
    for seed in range(1, 31):
        random.seed(seed)
        ga = {}   # variables of the class code after the run
        start = perf_counter()
        exec(code, ga)
        times.append(perf_counter() - start)
        plt.close()

        value = ga['best_value']
        values.append(value)
        weight = sum(item['weight'] for item, bit in zip(ga['items'], ga['best_sol']) if bit)
        gap = 100 * (optimal_value - value) / optimal_value
        generation = '-'
        if value == optimal_value:
            generation = ga['best_values'].index(optimal_value) + 1
            hits.append(generation)
        table.write('%d %d %d %.2f %s %.3f\n' % (seed, value, weight, gap, generation, times[-1]))
        # best and average values at each generation (for the plots)
        evolution.write('%d best %s\n' % (seed, ' '.join(map(str, ga['best_values']))))
        evolution.write('%d average %s\n' % (seed, ' '.join(map(str, ga['average_values']))))

    table.write('# value: best %d mean %.2f worst %d st.dev %.2f mean_gap_%% %.2f\n' % (
        max(values), np.mean(values), min(values), np.std(values, ddof=1),
        100 * (optimal_value - np.mean(values)) / optimal_value))
    table.write('# 1030 reached in %d of 30 seeds, generation: mean %.1f min %d max %d\n' % (
        len(hits), np.mean(hits), min(hits), max(hits)))
    table.write('# time_s: mean %.3f min %.3f max %.3f\n' % (np.mean(times), min(times), max(times)))
