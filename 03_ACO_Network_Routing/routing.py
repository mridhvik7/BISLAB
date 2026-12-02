import random

print("Name: Neelam Mridhvik Reddy")
print("USN: 1BM24CS344")
print("Ant Colony Optimization - Network Routing")
random.seed(344)

links = {
    "A": {"B": 2, "C": 5},
    "B": {"A": 2, "C": 2, "D": 3},
    "C": {"A": 5, "B": 2, "D": 2, "E": 4},
    "D": {"B": 3, "C": 2, "E": 2, "F": 6},
    "E": {"C": 4, "D": 2, "F": 1},
    "F": {"D": 6, "E": 1},
}
pheromone = {}
for router in links:
    for neighbor in links[router]:
        pheromone[router, neighbor] = 1.0

best_route = []
best_delay = float("inf")
source, destination = "A", "F"

for iteration in range(80):
    completed = []
    for ant in range(30):
        route = [source]
        delay_so_far = 0
        while route[-1] != destination:
            current = route[-1]
            choices = []
            weights = []
            for neighbor, delay in links[current].items():
                if neighbor not in route:
                    choices.append(neighbor)
                    strength = pheromone[current, neighbor]
                    weights.append(strength / delay ** 2)
            if not choices:
                break
            next_router = random.choices(choices, weights=weights)[0]
            delay_so_far += links[current][next_router]
            route.append(next_router)

        if route[-1] == destination:
            completed.append((route, delay_so_far))
            if delay_so_far < best_delay:
                best_route = route
                best_delay = delay_so_far

    for edge in pheromone:
        pheromone[edge] *= 0.5
    for route, cost in completed:
        for i in range(len(route) - 1):
            a, b = route[i], route[i + 1]
            pheromone[a, b] += 1 / cost
            pheromone[b, a] += 1 / cost

print()
print(f"Source: {source}   Destination: {destination}")
if best_route:
    print("Best route:", " -> ".join(best_route))
    print()
    print("Link        Delay")
    for i in range(len(best_route) - 1):
        a, b = best_route[i], best_route[i + 1]
        print(f"{a} -> {b}      {links[a][b]} ms")
    print(f"Total delay: {best_delay} ms")
else:
    print("No route found.")
