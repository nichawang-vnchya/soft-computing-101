# Example A: Lemonade stand (Hill Climbing template)
import random
random.seed(1)

def score(price):                     # CHANGE 1
    cups = 100 - 4 * price
    return (price - 5) * cups

price = 6.0                           # CHANGE 2
for step in range(200):
    new_price = price + random.uniform(-1, 1)
    if score(new_price) > score(price):
        price = new_price
    if step % 40 == 0:
        print(step, round(price, 2), round(score(price)))

print("Best price =", round(price, 2),
      "profit =", round(score(price)))
