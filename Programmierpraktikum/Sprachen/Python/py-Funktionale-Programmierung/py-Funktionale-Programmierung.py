# A1

fruits = ['apple', 'banana', 'blueberry', 'orange', 'peach', 'pear']
print("sorted by last letters:", sorted(fruits, key=lambda x: x[::-1]))

# A2

def choose_operator(word):
    if word.strip().lower() == "plus":
        return lambda a,b: a + b
    elif word.strip().lower() == "minus":
        return lambda a,b: a - b
    elif word.strip().lower() == "times":
        return lambda a,b: a * b
    elif word.strip().lower() == "divided by":
        return lambda a,b: a / b
    else:
        return None
    
print("\n8 times 3 =", choose_operator("times")(8, 3))
print("10 minus 4 =", choose_operator("minus")(10, 4))
print("15 divided by 3 =", choose_operator("divided by")(15, 3))
print("9 plus 7 =", choose_operator("plus")(9, 7))

# A3

def generate_substrings(text: str, delimiter: str):
    start = 0
    for i in range(len(text)):
        if text[i] == delimiter:
            yield text[start:i]
            start = i + 1

gen = generate_substrings("Generatoren sind sehr praktisch.", " ")
print("\nfirst three words:", list([next(gen) for _ in range(3)]))

# A4

numbers = list(range(10))
print("\ndivisible by 2", list(filter(lambda x: x % 2 == 0, numbers)))
print("divisible by 7", list(filter(lambda x: x % 7 == 0, numbers)))

# A5

def positions_of_matching_words(text, condition):
    result = []
    words = text.split()

    for i, word in enumerate(words):
        clean_word = word.replace(',','')
        if condition(clean_word):
            result.append((i, clean_word))
    return result

t = "Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy eirmod tempor invidunt ut labore."
res = positions_of_matching_words(t, lambda w: "y" in w)
print("\nposition of all words with letter 'y':", res)

# A6

import pprint

prod = ["Laptop", "Smartphone", "Tablet", "Monitor"]
prices = [999.00, 599.59, 299.95, 199.99]

some_products = [{"product": prod, "price": price} for prod, price in zip(prod, prices)]

print("\nproducts with prices")
pprint.pp(some_products)

# A7

def convert_currency(products, rate):
    return map(lambda p: {"product": p["product"], "price": p["price"] * rate}, products)
        
products_in_usd = convert_currency(some_products, 1.13)
p = next(products_in_usd)
print("\nThe", p["product"], "costs", p["price"], "USD")

# A8

# Funktion zum einfügen eines neuen Attributes 

def add_attributes(product, key, value):
    return {**product, key: value}

stock = (4, 0, 1, 7)

products_with_stock = [add_attributes(p, "stock", s) for p, s in zip(some_products, stock)]

product_with_no_stock = next((p for p in products_with_stock if p["stock"] == 0), None)

print("product not in stock:", product_with_no_stock)

# Imperative Version

# def add_attributes(product, key, value):
#     new_product = product.copy()
#     new_product[key] = value
#     return new_product

# products_with_stock = []

# for p, s in zip(some_products, stock):
#     new_product = add_attributes(p, "stock", s)
#     products_with_stock.append(new_product)

# product_with_no_stock = None

# for p in products_with_stock:
#     if p["stock"] == 0:
#         product_with_no_stock = p
#         break

# print("product not in stock:", product_with_no_stock)