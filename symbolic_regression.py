import random
data = [(0, 1), (1, 3), (2, 7), (3, 13), (4, 21)]
operators = ["+", "-", "*"]
terminals = ["x", "x^2", "1", "2"]
head, arity = 3, 2
tail = head * (arity - 1) + 1
length = head + tail
rng = random.Random(344)

def symbols(position):
    return operators + terminals if position < head else terminals

def decode(gene):
    children = {}
    end = 1
    i = 0
    while i < end:
        if gene[i] in operators:
            children[i] = (end, end + 1)
            end += 2
        i += 1
    return children

def evaluate(gene, tree, i, x):
    token = gene[i]
    if i not in tree:
        return x if token == "x" else x * x if token == "x^2" else int(token)
    left, right = tree[i]
    a = evaluate(gene, tree, left, x)
    b = evaluate(gene, tree, right, x)
    return a + b if token == "+" else a - b if token == "-" else a * b

def expression(gene, tree, i=0):
    if i not in tree:
        return gene[i]
    a, b = tree[i]
    return f"({expression(gene, tree, a)} {gene[i]} {expression(gene, tree, b)})"

def error(gene):
    tree = decode(gene)
    return sum(abs(evaluate(gene, tree, 0, x) - y) for x, y in data)

def fitness(gene):
    return 1000 / (1 + error(gene))
def select(population):
    return max(rng.sample(population, 3), key=fitness)
population = [[rng.choice(symbols(i)) for i in range(length)] for _ in range(60)]
for generation in range(101):
    best = max(population, key=fitness)
    if error(best) == 0 or generation == 100:
        break
    next_population = [best]
    while len(next_population) < len(population):
        a, b = select(population), select(population)
        cut = rng.randrange(1, length)
        child = a[:cut] + b[cut:]
        for i in range(length):
            if rng.random() < 0.12:
                child[i] = rng.choice(symbols(i))
        next_population.append(child)
    population = next_population
print("Name: Neelam Mridhvik Reddy")
print("USN: 1BM24CS344")
print("Symbolic Regression via Gene Expression Programming")
print("Target data:", data)
print("Generation:", generation)
print("Chromosome:", " ".join(best))
print("Discovered formula: y =", expression(best, decode(best)))
print(f"Final error: {error(best):.1f}")
print(f"Fitness: {fitness(best):.1f}")
