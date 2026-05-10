from pickle import APPEND

cities = ["Karachi" ,"Hyderbad" ,"lahore" ,"islamabad" ,"multan" ,"sialkot" ,]





# list.append(x)
# Add an item to the end of the list. Similar to a[len(a):] = [x].
# print(cities)
# cities.append("Hasham")
# print(cities)


# list.insert(i, x)
# Insert an item at a given position.
# print(cities)
# cities.insert(1,"hasham")
# print(cities)


# list.remove(x)
# Remove the first item from the list whose value is equal to x
# print(cities)
# cities.remove("sialkot")
# print(cities)


# list.pop([i])
# Remove the item at the given position in the list, and return it.
# print(cities)
# cities.pop(0)
# print(cities)



# list.index(x[, start[, end]])
# Return zero-based index of the first occurrence of x in the list.
# print(cities.index("lahore"))



# list.count(x)
# Return the number of times x appears in the list.
# print(cities.count("lahore"))




# list.sort(*, key=None, reverse=False)
# Sort the items of the list in place (the arguments can be used for sort customization, see sorted() for their explanation).
# cities.sort()
# print(cities)


# list.reverse()
# Reverse the elements of the list in place.
# cities.reverse()
# print(cities)


# list.copy()
# Return a shallow copy of the list. Similar to a[:].
# new_list = cities.copy()
# print(new_list)


# list.clear()
# Remove all items from the list. Similar to del a[:].
cities.clear()
print(cities)