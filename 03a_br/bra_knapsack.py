import random

# --------------------------
# Read OR-Library knapsack file
# --------------------------
def read_knapsack_instance(filename):
    with open(filename, "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    # First line: n capacity
    n, capacity = map(int, lines[0].split())
    # Second line: values
    values = list(map(int, lines[1].split()))
    # Third line: weights
    weights = list(map(int, lines[2].split()))

    assert len(values) == n and len(weights) == n, "Mismatch in item count"
    return values, weights, capacity

# --------------------------
# Greedy deterministic heuristic
# --------------------------
def greedy_knapsack(values, weights, capacity):
    n = len(values)
    items = list(range(n))
    items.sort(key=lambda i: values[i]/weights[i], reverse=True)

    chosen, total_value, total_weight = [], 0, 0
    for i in items:
        if total_weight + weights[i] <= capacity:
            chosen.append(i)
            total_weight += weights[i]
            total_value += values[i]
    return chosen, total_value, total_weight

# --------------------------
# Biased-randomized heuristic
# --------------------------
def biased_randomized_knapsack(values, weights, capacity, alpha=0.7):
    n = len(values)
    items = list(range(n))
    items.sort(key=lambda i: values[i]/weights[i], reverse=True)

    chosen, total_value, total_weight = [], 0, 0
    while items:
        k = len(items)
        probs = [(1-alpha) * (alpha**i) for i in range(k)]
        total = sum(probs)
        probs = [p/total for p in probs]
        idx = random.choices(range(k), weights=probs, k=1)[0]
        i = items.pop(idx)

        if total_weight + weights[i] <= capacity:
            chosen.append(i)
            total_weight += weights[i]
            total_value += values[i]
    return chosen, total_value, total_weight

# --------------------------
# Example usage with OR-Library instance
# --------------------------
if __name__ == "__main__":
    # Suppose you downloaded knapPI_1_50_1000.csv (50 items, capacity 1000)
    values, weights, capacity = read_knapsack_instance("knapPI_1_50_1000.csv")

    # Deterministic greedy
    chosen_g, val_g, w_g = greedy_knapsack(values, weights, capacity)
    print("Greedy solution value:", val_g, " weight:", w_g)

    # Biased-randomized multi-start
    best_value = 0
    best_solution = None
    runs = 1000
    alpha = 0.2
    for _ in range(runs):
        chosen, val, w = biased_randomized_knapsack(values, weights, capacity, alpha=alpha)
        if val > best_value:
            best_value = val
            best_solution = (chosen, val, w)

    print(f"Best biased-randomized solution after {runs} runs: value={best_solution[1]}, weight={best_solution[2]}")
