import math
import random

print("Name: Neelam Mridhvik Reddy")
print("USN: 1BM24CS344")
print("Cuckoo Search - Cylindrical Tank Design")
random.seed(344)

volume = 1.0  # 1 cubic metre = 1,000 litres
nest_count = 16
abandon_count = nest_count // 4


def height(radius):
    return volume / (math.pi * radius ** 2)


def area(radius):
    return 2 * math.pi * radius ** 2 + 2 * math.pi * radius * height(radius)


nests = []
for i in range(nest_count):
    nests.append(random.uniform(0.2, 1.2))

for iteration in range(70):
    for i in range(nest_count):
        # A small denominator gives an occasional long jump.
        direction = random.gauss(0, 1)
        scale = abs(random.gauss(0, 1)) + 0.000001
        step = 0.03 * direction / scale ** (1 / 1.5)
        candidate = max(0.2, min(1.2, nests[i] + step))
        if area(candidate) < area(nests[i]):
            nests[i] = candidate

    nests.sort(key=area)
    for i in range(nest_count - abandon_count, nest_count):
        nests[i] = random.uniform(0.2, 1.2)

radius = min(nests, key=area)
print()
print("Capacity : 1000 litres")
print(f"Radius   : {radius:.4f} m")
print(f"Diameter : {2 * radius:.4f} m")
print(f"Height   : {height(radius):.4f} m")
print(f"Surface area: {area(radius):.4f} sq m")
print()
print(f"Area with a 1 m radius: {area(1):.4f} sq m")
print(f"Area saved           : {area(1) - area(radius):.4f} sq m")
