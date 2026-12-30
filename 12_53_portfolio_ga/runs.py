# Run POP_GA_DEAP.py (class code by Angel A. Juan) with seeds 1 to 10 on each instance.
# Only line 9 of the class code is adapted, when it runs: the name of the data file.
import random
from time import perf_counter
import numpy as np
import matplotlib
matplotlib.use('Agg')   # do not open the plot window

optimal_risk = {1: 0.02241375, 2: 0.022634}   # from the comments in the data files

with open('POP_GA_DEAP.py', 'r') as file:
    code = file.read()

with open('results.txt', 'w') as table, open('evolution.txt', 'w') as evolution:
    table.write('instance seed weights sum return risk gap_% time_s\n')
    for k in [1, 2]:
        risks, times = [], []
        for seed in range(1, 11):
            random.seed(seed)
            np.random.seed(seed)
            ga = {}   # variables of the class code after the run
            start = perf_counter()
            exec(code.replace('rpop_data_2.txt', f'rpop_data_{k}.txt'), ga)
            times.append(perf_counter() - start)

            best = ga['best_solution']
            risks.append(best.fitness.values[0])
            gap = 100 * (risks[-1] - optimal_risk[k]) / optimal_risk[k]
            weights = ','.join('%.4f' % weight for weight in best)
            table.write('%d %d %s %.4f %.4f %.6f %.2f %.1f\n' % (k, seed, weights, sum(best),
                np.dot(best, ga['expected_returns']), risks[-1], gap, times[-1]))
            # best feasible risk so far at each generation (for the plots)
            evolution.write('%d %d %s\n' % (k, seed, ' '.join(map(str, ga['plotted_best_fitness']))))

        mean = np.mean(risks)
        table.write('# instance %d: best %.6f mean %.6f st.dev %.6f gap_best_%% %.2f gap_mean_%% %.2f mean_time_s %.1f\n' % (
            k, min(risks), mean, np.std(risks, ddof=1), 100 * (min(risks) / optimal_risk[k] - 1),
            100 * (mean / optimal_risk[k] - 1), np.mean(times)))
