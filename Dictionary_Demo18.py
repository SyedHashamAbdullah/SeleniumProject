

# Dictionaries are used to store data in key: value paris .They are changeable and do not allow duplicate value
demo_dict = {}
demo_dict1 = {1:20, 2:45, 3:50, 6:67,}  # here 1:20 1 show key integer and 20 show value
demo_dict2 = {"qa":"testurl", "uat":"uaturl",}
demo_dict3 = {'qa':34, 3:"uaturl",}


# Defining dictionaries
# print(demo_dict2['qa'])  #testurl
# print(demo_dict1[6])  # by key you can access dict  67
# print(type(demo_dict))  #<class 'dict'>

# Accessing items to dictionary

# print(demo_dict2)  #{'qa': 'testurl', 'uat': 'uaturl', 'prod': 'produrl', 1: 56}
# print(demo_dict3['qa'])   #34

# Adding item to dictionary
demo_dict2['prod']='produrl'  #this to add items in demo_dict2
demo_dict2[1] = 56  #this to add items integer in demo_dict2


# Removing items from dictionary
# print(demo_dict2.pop(1))
# print(demo_dict2)


