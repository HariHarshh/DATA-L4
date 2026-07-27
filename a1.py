basket1 = {"mango", "banana", "mango", "apple", "grape"}
basket2 = {"mango", "kiwi", "banana", "kiwi"}
print("Basket 1:", basket1)
print("Basket 2:", basket2)

basket1.add("orange")
print("Basket 1 after adding orange:", basket1)

common_fruits = basket1.intersection(basket2)
print("Fruits in both baskets:", common_fruits)

all_fruits= basket1.union(basket2)
print("all Fruits in both basket:", all_fruits)
