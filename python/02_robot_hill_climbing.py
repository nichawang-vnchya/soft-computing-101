# Case 1: Robot on a hill (Hill Climbing)
import random
random.seed(3)

def height(x):                 # the hill
    return -(x - 7) ** 2 + 49

x = 1.0                        # start at the foot
path = [x]

for step in range(30):
    new_x = x + random.uniform(-1, 1)
    if height(new_x) > height(x):
        x = new_x
    path.append(x)

print("Robot stops at x =", round(x, 2))

import matplotlib.pyplot as plt

mountain_x = [i / 10 for i in range(0, 151)]
mountain_y = [height(m) for m in mountain_x]
plt.plot(mountain_x, mountain_y,
         color="green", label="mountain")
plt.scatter(path, [height(p) for p in path],
            c=range(len(path)), cmap="Reds",
            label="robot steps")
plt.xlabel("x")
plt.ylabel("height")
plt.legend()
plt.show()
