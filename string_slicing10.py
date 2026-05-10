# s[i:j] - slice of a from i to j here
# s[i:j:k] - slice of s from i to j with step k
# s[startindex:endindex:step]


s = "welcomeeeee to software testing mentor and rcv academy"

# print(s[0])  #only w on index 0
# print(s[0:-1])  # here start from 0 index and till before last value which is y
# print(s[-1])   # here - show letters from reverse

# print(s[-7:])    # start from -7 chich is academy and print else till last
# # print(s[11:24])
# # print(s[4:10:2])  # at 4 we have o and at 10 we have e ,
# #                 # what 2 did here it after 4 it count 2 letters
# #                  # and then print e and then 2 characters then e
# print(s[::-1])   # for reverse order buz last number is step and -1 is start to print in reverse

y = "name, age, city"
print(y.index(','))  # show index of ,
print(y[0:y.index(',')]) # start from 0 index and print till ,
