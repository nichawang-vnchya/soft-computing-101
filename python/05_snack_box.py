# Example B: Snack box (Genetic Algorithm template)
import random
random.seed(5)

snacks = ["chips", "cookie", "jelly", "milk",
          "fruit", "candy", "nuts", "yogurt"]
price = [20, 15, 10, 12, 18, 5, 25, 14]
yum = [8, 7, 5, 4, 9, 3, 8, 6]
BUDGET = 50

def random_box():           # CHANGE 1
    box = []
    for i in range(len(snacks)):
        box.append(random.randint(0, 1))
    return box

def score(box):              # CHANGE 2
    cost = 0
    points = 0
    for i in range(len(snacks)):
        if box[i] == 1:
            cost = cost + price[i]
            points = points + yum[i]
    if cost > BUDGET:
        return 0
    return points

def make_child(mom, dad):
    child = []
    for i in range(len(snacks)):
        if random.random() < 0.5:
            part = mom[i]
        else:
            part = dad[i]
        if random.random() < 0.1:  # CHANGE 3
            part = 1 - part        # flip
        child.append(part)
    return child

family = []
for i in range(20):
    family.append(random_box())

for generation in range(30):
    family.sort(key=score, reverse=True)
    best = family[0]
    parents = family[:5]
    new_family = [best]
    while len(new_family) < 20:
        mom = random.choice(parents)
        dad = random.choice(parents)
        new_family.append(make_child(mom, dad))
    family = new_family

family.sort(key=score, reverse=True)
best = family[0]
for i in range(len(snacks)):
    if best[i] == 1:
        print(snacks[i], price[i], "baht")
print("Yum score =", score(best))
