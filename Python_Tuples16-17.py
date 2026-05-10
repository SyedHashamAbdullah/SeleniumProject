# Tuples are indexed allow duplicate values and cannot be modified (immutable)

demo_tuples1 = (1,2,4,5,6,7,)
demo_tuples2 = ("Karachi" ,"Karachi" ,"Hyderbad" ,"lahore" ,"islamabad" ,"multan" ,"sialkot" ,)
demo_tuples3 = (True, False, True, False,)
demo_tuples4 = (True, 1, "Karachi",23.45)

# print(demo_tuples2[0])
# #print(demo_tuples2.append("Karachi")) # you cant modify tuples
# print(len(demo_tuples2))
# print(type(demo_tuples2))


#video 17 tuples methods
#
# print(demo_tuples2.count("Karachi")) # show karachi comes two time
# print(demo_tuples2.index("lahore"))
#
# for x in demo_tuples2:
#     print(x)
#
joint_tuples = demo_tuples1 + demo_tuples2
print(joint_tuples)