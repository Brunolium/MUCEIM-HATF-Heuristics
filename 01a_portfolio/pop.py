from time import perf_counter
from pyomo.environ import *

SCALE = 1000   # the risk is multiplied by 1000: HiGHS stalls with very small values
STEP = 10      # take 1 of every 10 thresholds in portef: 200 points per frontier


# Read a port file: n, then (mean, st. dev.) per asset, then (i, j, correlation)
def read_port(filename):
    with open(filename, 'r') as file:
        lines = [line.split() for line in file if line.strip()]
    n = int(lines[0][0])
    m, sd, cov = {}, {}, {}
    for i in range(1, n + 1):
        m[i], sd[i] = float(lines[i][0]), float(lines[i][1])
    for i, j, r in lines[n + 1:]:
        i, j = int(i), int(j)
        cov[i, j] = cov[j, i] = float(r) * sd[i] * sd[j]
    return m, cov


model = AbstractModel()

# Assets
model.A = Set()

# Expected return of each asset
model.m = Param(model.A)
# Covariance between each pair of assets
model.s = Param(model.A, model.A)
# Minimum return requested (mutable: it changes along the frontier)
model.R = Param(mutable=True)

# Fraction of the budget invested in each asset
model.x = Var(model.A, within=NonNegativeReals)

# Minimize the risk (variance) of the portfolio
def risk_rule(model):
    return SCALE * sum(model.s[i,j]*model.x[i]*model.x[j] for i in model.A for j in model.A)
model.risk = Objective(rule=risk_rule)

# Use all the budget
def budget_rule(model):
    return sum(model.x[i] for i in model.A) == 1
model.budget = Constraint(rule=budget_rule)

# Reach the minimum return
def return_rule(model):
    return sum(model.m[i]*model.x[i] for i in model.A) >= model.R
model.min_return = Constraint(rule=return_rule)


# Build the model with the data of one instance
def build(filename, R):
    m, cov = read_port(filename)
    return model.create_instance({None: {'A': {None: list(m)}, 'm': m, 's': cov, 'R': {None: R}}})


# Read a portef file: (return, variance) of each point of the published frontier
def read_portef(filename):
    with open(filename, 'r') as file:
        return [(float(line.split()[0]), float(line.split()[1])) for line in file if line.strip()]


# Solve the model for each threshold R: list of (R, risk) and solving time (s)
def frontier(instance, thresholds):
    solver = SolverFactory('highs')
    points, seconds = [], 0
    for R in thresholds:
        instance.R = R
        start = perf_counter()
        solver.solve(instance)   # raises an error if no optimal solution is found
        seconds += perf_counter() - start
        points.append((R, value(instance.risk) / SCALE))
    return points, seconds


if __name__ == '__main__':
    with open('results.txt', 'w') as table:
        table.write('instance assets points build_s solve_s mean_gap_% max_gap_%\n')
        for k in range(1, 6):
            published = read_portef(f'portef{k}.txt')[::STEP]

            start = perf_counter()
            instance = build(f'port{k}.txt', published[0][0])
            build_s = perf_counter() - start
            points, solve_s = frontier(instance, [R for R, risk in published])

            # Gap (%) between our risk and the published one, for the same R
            gaps = [100 * (risk - best) / best for (R, risk), (R, best) in zip(points, published)]
            row = 'port%d %d %d %.2f %.2f %.6f %.6f' % (k, len(instance.A), len(points),
                build_s, solve_s, sum(gaps) / len(gaps), max(gaps, key=abs))
            print(row)
            table.write(row + '\n')

            with open(f'frontier{k}.txt', 'w') as file:
                for R, risk in points:
                    file.write('%.10f %.10f\n' % (R, risk))
