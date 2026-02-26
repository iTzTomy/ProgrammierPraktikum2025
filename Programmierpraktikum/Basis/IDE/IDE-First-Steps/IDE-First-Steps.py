def get_permutations(string, i=0):
    res = []
    if i == len(string):
        res.append(string)

    for j in range(i, len(string)):
        chars = list(string)
        chars[i], chars[j] = chars[j], chars[i]
        res.extend(get_permutations("".join(chars), i + 1))
    return res

# Ergebnis

ergebnis = get_permutations("FUB")

# Ausgabe A3

# print(ergebnis)

# Ausgabe A4

print(ergebnis, end="\nHelloWorld\n")

