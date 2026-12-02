import random

print("Name: Neelam Mridhvik Reddy")
print("USN: 1BM24CS344")
print("Grey Wolf Optimizer - Exam Timetable")
random.seed(344)

subjects = ["AI", "Networks", "Algorithms", "Design", "Data Science"]
slots = ["Mon 9:00 AM", "Mon 2:00 PM", "Tue 9:00 AM"]
# Each pair shares at least one student and needs different slots.
conflicts = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 4)]
wolf_count = 12
iterations = 35
last_slot = len(slots) - 1


def clashes(wolf):
    count = 0
    for first, second in conflicts:
        if round(wolf[first]) == round(wolf[second]):
            count += 1
    return count


wolves = []
for i in range(wolf_count):
    wolf = []
    for _ in subjects:
        wolf.append(random.uniform(0, last_slot))
    wolves.append(wolf)

best = min(wolves, key=clashes)[:]
for iteration in range(iterations):
    wolves.sort(key=clashes)
    alpha, beta, delta = wolves[:3]
    a = 2 * (1 - iteration / iterations)

    for i in range(3, wolf_count):
        for j in range(len(subjects)):
            current = wolves[i][j]
            total = 0
            for leader in (alpha, beta, delta):
                pull = a * (2 * random.random() - 1)
                distance = abs(2 * random.random() * leader[j] - current)
                total += leader[j] - pull * distance
            average = total / 3
            wolves[i][j] = max(0, min(last_slot, average))

    candidate = min(wolves, key=clashes)
    if clashes(candidate) < clashes(best):
        best = candidate[:]

print()
print(f"{'Time slot':<16}Exams")
for slot in range(len(slots)):
    exams = []
    for i in range(len(subjects)):
        if round(best[i]) == slot:
            exams.append(subjects[i])
    print(f"{slots[slot]:<16}{', '.join(exams)}")

first_draft = [0, 0, 1, 1, 2]
print()
print("Clashing subject pairs in sample draft:", clashes(first_draft))
print("Clashing subject pairs in final timetable:", clashes(best))
