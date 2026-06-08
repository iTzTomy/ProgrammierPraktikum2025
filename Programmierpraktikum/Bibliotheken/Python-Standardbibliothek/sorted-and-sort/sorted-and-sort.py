import operator

what = "Tupel von Alter, Gewicht, Körpergröße"
data = [
    (22, 69, 177,), 
    (22, 71, 172,), 
    (48, 72, 174,), 
    (38, 89, 179,), 
    (71, 59, 170,), 
]

# A3
def height(mytuple: tuple[int, int, int]) -> int:
    return mytuple[2]


# A5
def excess_weight(mytuple: tuple[int, int, int]) -> int:
    return mytuple[1] - (mytuple[2] - 100)
 

# A6
class MyTuple(tuple):
    # A7
    def __lt__(self, other: 'MyTuple') -> bool:
        if not self.is_big and other.is_big:
            return True
        else:
            return tuple(self) < tuple(other)
 
    @property
    def is_big(self) -> bool:
        return self[2] > 172



print(what)
print(data)


#A1
print("Sortiert:")
print(sorted(data))  # Schritt 1

print("Sortiert nach Körpergröße 1:")
print(sorted(data, key=height))  # Schritt 2


# A4
print("Sortiert nach Körpergröße 2:")
print(sorted(data, key=operator.itemgetter(2)))  # Schritt 3

print("Sortiert nach Übergewicht:")
print(sorted(data, key=excess_weight))  # Schritt 4

# A8
data2 = [MyTuple(t) for t in data]
data2.sort()

# A9
print("Sortiert in Gewichtsgruppen:")
print(data2)  # Schritt 5