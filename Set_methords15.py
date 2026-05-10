demo_set1 = {"Karachi" ,"Hyderbad" ,"lahore" ,"islamabad" ,"multan" ,"sialkot" ,}

demo_set2 = {"Karachi" ,"Hyderbad" ,"lahore" ,"islamabad" ,"multan" ,"sialkot" ,"peshawar" ,"sawat" ,}





#
#
#
# # add(elem) - add element elem to the set.
#
# print(demo_set1)
# demo_set1.add("Hasham")
# print(demo_set1)
#
# #remove(elem) - Remove element elem from the set. Raise keyError if elem is not contain
# demo_set1.remove("Hasham")
# print(demo_set1)
#
# # discard(elem) - Remove element elem from the set if it is present.
# demo_set1.discard("lahore")
# print(demo_set1)
#
# # pop() - Remove any index value every time when we run it
# demo_set1.pop()
# print(demo_set1)
#
# # clear() - Remove all elements from the set.
# demo_set1.clear()
# print(demo_set1)

# joining two sets
# union() it will join two set and set didnt have duplicate vale so it will print new values as well
# demo_set3 = demo_set1.union(demo_set2)
# print(demo_set3)

# # update()
# demo_set1.update(demo_set2) #here it will update demoset1 with value of demoset2
# print(demo_set1)


# Keep only duplicates
# intersection()
# demo_set3 = demo_set1.intersection(demo_set2)
# print(demo_set3)
#
# # intersection_update()
# demo_set1.intersection_update(demo_set2)
# print(demo_set1)


# keep all excluding duplicates
# symmetric_difference()
# demo_set3 = demo_set1.symmetric_difference(demo_set2)
# print(demo_set3)
#
#
# # symmetric_difference_update()
# demo_set1.symmetric_difference_update(demo_set2)
# print(demo_set1)


# Returns set containing difference between two or more sets
# difference()
# demo_set3 = demo_set1.difference(demo_set2)
# print(demo_set3)
# demo_set3 = demo_set2.difference(demo_set1)
# print(demo_set3)

# difference_update()
# demo_set1.difference_update(demo_set2)
# # print(demo_set1)
# demo_set2.difference_update(demo_set1)
# print(demo_set2)

# # issubset()
# demo_set3 = demo_set1.issubset(demo_set2)
# print(demo_set3)
# demo_set3 = demo_set2.issubset(demo_set1)
# print(demo_set3)

#issuperset()
demo_set3 = demo_set2.issuperset(demo_set1)
print(demo_set3)
demo_set3 = demo_set1.issuperset(demo_set2)
print(demo_set3)




















