# A1
import random
random.seed("propra")

# A2
print("[-10,10]:\t", random.uniform(-10, 10))


# A3
print("-1000..1000:\t", [random.randint(-1000, 1000) for _ in range(4)])


# A4
normal_list = [random.gauss(10, 3) for _ in range(5)]
print("normalverteilt:\t", normal_list)


# A5
random.shuffle(normal_list)
print("permutiert:\t", normal_list)


# A6
print("davon 2:\t", random.sample(normal_list, 2))


# A7
def throw_dice(k, n):
    return random.choices(range(1, n + 1), k=k)


# A8
print("Würfeln:\t", throw_dice(10, 6))