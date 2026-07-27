import array as arr
fruit_counts = arr.array('i', [2, 3, 4, 5])
print("Fruit counts array:", fruit_counts)

fruit_counts.insert(0, 1)
fruit_counts. append(6)
print("Fruit counts after adding items:", fruit_counts)

count_of_4 = fruit_counts. count(4)
print("Number of times 4 appears:", count_of_4)

fruit_counts.reverse()
print("Reversed fruit counts array:", fruit_counts)