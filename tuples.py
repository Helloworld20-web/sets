grocery_store1 = ("Apples", "Bananas", "Oranges", "Cake")
grocery_store2 = ("Milk", "Cake", "Cheese", "Ham")

all_stores = (grocery_store1, grocery_store2)

print(all_stores[0][-1])
print(all_stores[1][2])

print("For loop to see all the items for grocery_store1")

for i in all_stores:
    print(i)