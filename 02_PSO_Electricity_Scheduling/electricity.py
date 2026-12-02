import random

print("Name: Neelam Mridhvik Reddy")
print("USN: 1BM24CS344")
print("Particle Swarm Optimization - Electricity Scheduling")
random.seed(344)

# Name, power in kW, hours used, earliest and latest start slots.
appliances = [
    ("Washer", 1.0, 2, 0, 3),
    ("Dishwasher", 1.5, 1, 1, 4),
    ("Water heater", 2.0, 1, 2, 5),
]
rates = [8, 9, 6, 4, 3, 7]  # Rs per kWh, starting at 6 PM


def bill(position):
    total = 0
    for i in range(len(appliances)):
        _, power, hours, _, _ = appliances[i]
        start = round(position[i])
        for slot in range(start, start + hours):
            total += power * rates[slot]
    return total


positions = []
velocities = []
for _ in range(12):
    position = []
    for _, _, _, first, last in appliances:
        position.append(random.uniform(first, last))
    positions.append(position)
    velocities.append([0] * len(appliances))

personal_best = [position[:] for position in positions]
global_best = min(personal_best, key=bill)[:]

for _ in range(35):
    for i in range(len(positions)):
        for j in range(len(appliances)):
            _, _, _, first, last = appliances[j]
            x = positions[i][j]
            own = personal_best[i][j] - x
            swarm = global_best[j] - x
            speed = 0.6 * velocities[i][j]
            speed += 1.4 * random.random() * own
            speed += 1.4 * random.random() * swarm
            velocities[i][j] = speed
            positions[i][j] = max(first, min(last, x + speed))

        if bill(positions[i]) < bill(personal_best[i]):
            personal_best[i] = positions[i][:]
        if bill(personal_best[i]) < bill(global_best):
            global_best = personal_best[i][:]

original_schedule = [0, 1, 2]
print()
print(f"{'Appliance':<16}{'Original start':<17}New start")
for i in range(len(appliances)):
    old_time = f"{6 + original_schedule[i]}:00 PM"
    new_time = f"{6 + round(global_best[i])}:00 PM"
    print(f"{appliances[i][0]:<16}{old_time:<17}{new_time}")

original = bill(original_schedule)
optimized = bill(global_best)
print()
print(f"Original bill : Rs {original:.2f}")
print(f"Optimized bill: Rs {optimized:.2f}")
print(f"Savings       : Rs {original - optimized:.2f}")
