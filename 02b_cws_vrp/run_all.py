""" Solves the 33 instances with the CWS heuristic and compares them with the JORS table """
# New file [D3]. jors_table.csv: columns "CWS Sol.", "Best-known Sol." and "# routes BKS" of
# Table 1 in Juan et al. (2011), JORS 62(6), 1085-1097.

import csv
import statistics
import time
from cws_heuristic import instances, readNodes, createSavingsList, cws

REPETITIONS = 10  # the time reported is the median of these runs

with open('jors_table.csv') as f:
    jors = {row['instance']: row for row in csv.DictReader(f)}

with open('results.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['instance', 'nodes', 'vehCap', 'tieOrder', 'cost', 'cwsJORS', 'gapJORS',
                     'bks', 'gapBKS', 'routes', 'routesBKS', 'timeMs', 'timeQ1', 'timeQ3'])
    for tieOrder in ['class', 'reversed']:
        gaps, times, matches = [], [], 0
        for name, vehCap in instances.items():
            nodes = readNodes(name)
            runs = []
            for _ in range(REPETITIONS):
                start = time.perf_counter()
                savingsList = createSavingsList(nodes, reverseTies=(tieOrder == 'reversed'))
                sol = cws(nodes, savingsList, vehCap)
                runs.append(1000 * (time.perf_counter() - start))
            cost = round(sol.cost, 2)  # two decimals, as in the JORS table
            ref, bks = float(jors[name]['cws']), float(jors[name]['bks'])
            matches += abs(cost - ref) < 0.015  # equal, or 0.01 apart (rounding)
            gaps.append(100 * (cost - ref) / ref)
            q1, median, q3 = statistics.quantiles(runs, n=4)  # quartiles, for the error bars
            times.append(median)
            writer.writerow([name, len(nodes), vehCap, tieOrder, cost, ref, round(gaps[-1], 4),
                             bks, round(100 * (cost - bks) / bks, 4), len(sol.routes),
                             jors[name]['routesBKS'], round(median, 2), round(q1, 2), round(q3, 2)])
        print(f'Tie order: {tieOrder:8s} | matches with JORS: {matches}/{len(gaps)} | '
              f'mean gap: {statistics.mean(gaps):.3f} % | mean time: {statistics.mean(times):.1f} ms')
