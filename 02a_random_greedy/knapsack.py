# Knapsack problem: greedy construction vs random search on Pisinger's
# low-dimensional instances
# greedy_knapsack: Angel A. Juan, deck 02a, slide 36 (unchanged)
# random_knapsack: Angel A. Juan, deck 02a, slide 35 (unchanged)
# read_instance: adapted from Knapsack_GA.py, Angel A. Juan, deck 12, slides 40-43

import random
import time
import numpy as np

instances = ['f1_l-d_kp_10_269', 'f2_l-d_kp_20_878', 'f3_l-d_kp_4_20',
             'f4_l-d_kp_4_11', 'f5_l-d_kp_15_375', 'f6_l-d_kp_10_60',
             'f7_l-d_kp_7_50', 'f8_l-d_kp_23_10000', 'f9_l-d_kp_5_80',
             'f10_l-d_kp_20_879']


# Each file has "n capacity" in the first line and "value weight" in the others
def read_instance(name):
    rows = []
    with open('low-dimensional/' + name, 'r') as file:
        for line in file:
            rows.append(list(map(float, line.strip().split())))
    capacity = rows[0][1]
    values = [row[0] for row in rows[1:]]
    weights = [row[1] for row in rows[1:]]
    with open('low-dimensional-optimum/' + name, 'r') as file:
        optimum = float(file.read())
    return weights, values, capacity, optimum


# Greedy construction for the 0-1 knapsack problem
def greedy_knapsack(weights, values, capacity):
    n = len(values)
    # Compute value/weight ratio
    items = [(i, values[i]/weights[i]) for i in range(n)]
    # Sort items by ratio in descending order
    items.sort(key=lambda x: x[1], reverse=True)

    total_value = 0
    total_weight = 0
    solution = [0]*n

    for i, _ in items:
        if total_weight + weights[i] <= capacity:
            solution[i] = 1
            total_weight += weights[i]
            total_value += values[i]

    return solution, total_value, total_weight


# Random search for the 0-1 knapsack problem
def random_knapsack(weights, values, capacity, iterations=10000):
    n = len(values)
    best_solution = [0]*n
    best_value = 0

    for _ in range(iterations):
        # Randomly generate a candidate solution
        candidate = [random.randint(0, 1) for _ in range(n)]
        total_weight = sum(candidate[i]*weights[i] for i in range(n))
        total_value = sum(candidate[i]*values[i] for i in range(n))

        if total_weight <= capacity and total_value > best_value:
            best_value = total_value
            best_solution = candidate

    return best_solution, best_value, sum(best_solution[i]*weights[i] for i in range(n))


# Run both methods 10 times per instance (seeds 1 to 10)
with open('results.txt', 'w') as file:
    print('instance n optimum greedy greedy_gap greedy_time',
          'rs_best rs_mean rs_std rs_gap rs_time rs_values', file=file)
    for name in instances:
        weights, values, capacity, optimum = read_instance(name)
        greedy_times, rs_times, rs_values = [], [], []
        for seed in range(1, 11):
            random.seed(seed)
            start = time.perf_counter()
            _, greedy_value, _ = greedy_knapsack(weights, values, capacity)
            stop = time.perf_counter()
            greedy_times.append(stop - start)

            start = time.perf_counter()
            _, rs_value, _ = random_knapsack(weights, values, capacity)
            stop = time.perf_counter()
            rs_times.append(stop - start)
            rs_values.append(rs_value)

        rs_mean = np.mean(rs_values)
        greedy_gap = 100 * (optimum - greedy_value) / optimum
        rs_gap = 100 * (optimum - rs_mean) / optimum
        row = (f'{name} {len(values)} {optimum:.4f} {greedy_value:.4f} '
               f'{greedy_gap:.4f} {np.mean(greedy_times):.7f} '
               f'{max(rs_values):.4f} {rs_mean:.4f} {np.std(rs_values, ddof=1):.4f} '
               f'{rs_gap:.4f} {np.mean(rs_times):.4f} '
               + ','.join(f'{v:.4f}' for v in rs_values))
        print(row)
        print(row, file=file)
