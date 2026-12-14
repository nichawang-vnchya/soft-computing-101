# Case 2: Evolve your name (Genetic Algorithm)
import random
import matplotlib.pyplot as plt
random.seed(7)
TARGET = "HELLO"             # your name here!
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def random_word():
    word = ""
    for i in range(len(TARGET)):
        word = word + random.choice(LETTERS)
    return word

def score(word):
    points = 0
    for i in range(len(TARGET)):
        if word[i] == TARGET[i]:
            points = points + 1
    return points

def make_child(mom, dad):
    child = ""
    for i in range(len(TARGET)):
        if random.random() < 0.5:     # coin flip
            letter = mom[i]
        else:
            letter = dad[i]
        if random.random() < 0.05:    # mutation 5%
            letter = random.choice(LETTERS)
        child = child + letter
    return child

family = []
for i in range(20):
    family.append(random_word())

best_scores = []
for generation in range(300):
    family.sort(key=score, reverse=True)
    best = family[0]
    best_scores.append(score(best))
    print(generation, best, score(best))
    if score(best) == len(TARGET):
        break
    parents = family[:5]
    new_family = [best]
    while len(new_family) < 20:
        mom = random.choice(parents)
        dad = random.choice(parents)
        new_family.append(make_child(mom, dad))
    family = new_family

plt.plot(best_scores, marker="o")
plt.xlabel("generation")
plt.ylabel("best score")
plt.show()
