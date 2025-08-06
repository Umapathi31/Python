import random

random_integer = random.randint(1, 100)
if random_integer <= 50:
    print("heads")
else:
    print("tails")

random_number = random.random()
print(random_number)

random_float = random.uniform(1, 100)
print(random_float)
