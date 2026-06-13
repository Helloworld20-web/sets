grocery_store1 = {"Apples", "Bananas", "Oranges", "Cake", "Apples"}
grocery_store2 = {"Milk", "Cake", "Cheese", "Ham", "Cake"}

print(grocery_store1)
print(grocery_store2)

union = grocery_store1.union(grocery_store2)
print(union)

common = grocery_store1.intersection(grocery_store2)
print(common)

difference = grocery_store1.difference(grocery_store2)
print(difference)

difference2 = grocery_store2.difference(grocery_store1)
print(difference2)

symmetric_difference = grocery_store1.symmetric_difference(grocery_store2)
print(symmetric_difference)