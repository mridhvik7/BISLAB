import random

print("Name: Neelam Mridhvik Reddy")
print("USN: 1BM24CS344")
print("Parallel Cellular Algorithm - Function Minimization")
random.seed(344)


def fitness(x):
    return x * x


cells = []
for _ in range(12):
    cells.append(random.uniform(-10, 10))

print()
print("Minimize f(x) = x^2 for -10 <= x <= 10")
print()
print(f"{'Round':<8}{'Best x':>13}{'f(x)':>14}")
best = min(cells, key=fitness)
print(f"{0:<8}{best:>13.8f}{fitness(best):>14.3e}")

for iteration in range(80):
    next_cells = []
    step_size = 0.5 / (iteration + 1)

    for i in range(len(cells)):
        left = cells[i - 1]
        right = cells[(i + 1) % len(cells)]
        best_neighbor = min([left, cells[i], right], key=fitness)
        candidate = best_neighbor + random.uniform(-step_size, step_size)
        candidate = max(-10, min(10, candidate))

        if fitness(candidate) < fitness(best_neighbor):
            next_cells.append(candidate)
        else:
            next_cells.append(best_neighbor)

    # Every cell reads the old values before swapping in the new ones.
    cells = next_cells
    round_no = iteration + 1
    if round_no in (20, 40, 80):
        best = min(cells, key=fitness)
        print(f"{round_no:<8}{best:>13.8f}{fitness(best):>14.3e}")

print()
print(f"Smallest f(x) found: {fitness(best):.3e}")
