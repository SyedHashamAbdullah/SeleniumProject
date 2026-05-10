#  # len(s) :Return the number of item in an object,if object is string it will retun string lenght
# x = "rcv academy"
# len(x)
# print(len(x))

# str()  : Converts specified value into a string
# y = 5472384274
# print(str(y))

# upper() : Converts a string into upper case.
# x = "rcv academy"
# print(x.upper())

# count(sub[, start[, end]]) : Returns the number of times a specified value is found in the string.
# x = "rcv academy rcv Academy rcv academy rcv Academy rcv academy rcv Academy"
# print(x.count("rcv"))
# print(x.count("rcv" ,10, 30))

# isupper() : Return true if all charachters in the string are upper case.
# x = "rcv academy"
# a = x.upper()
# print(a.isupper()) # buz its in upper case True
# print(a.islower())  # buz its in upper case False

# inlower() : Returns True if all charachters in the string are lower case.
# x = "rcv academy"
# a = x.upper()
# print(a.isupper()) # buz its in upper case True
# print(a.islower())  # buz its in upper case False


# split(sep=None, maxsplit=-1) : Splits the string at the specified separator, and retuns a list.
# x = "rcv academy rcv Academy rcv academy rcv Academy rcv academy rcv Academy"
# print(x.split()) # if you didnt specify any thing in split it will split by space to ,.


# rsplit : Splits a string into a list, starting from the right.
# x = "rcv academy rcv Academy rcv academy rcv Academy rcv academy rcv Academy"
# print(x.rsplit("Academy"))

# strip(): Returns a trimmed version of the string
# x = "      ';';';77rcv academy rcv Academy rcv academy rcv Academy       ';';';77"
# print(x.strip(';7 \''))  # to remove special characters () this will only remove spaces

# lstrip([chars]) : Removes any leading characters
# x = "      ';';';77rcv academy rcv Academy rcv academy rcv Academy       ';';';77"
# print(x.lstrip(';7 \''))  # to remove special characters () this will only remove spaces

# rstrip([chars]) : Removes any trailing characters
# x = "      ';';';77rcv academy rcv Academy rcv academy rcv Academy       ';';';77"
# print(x.rstrip(';7 \''))  # to remove special characters () this will only remove spaces

# replace(old, new[, count]) : Replace a specified phrase with another specified phrase
# x = "rcv academy rcv Academy rcv academy rcv Academy "
# print(x.replace('rcv',' New',2))

# find([, start[, end]]) : Searches the string for a specified value and returnd the position of where it was found
# y = 5472384274
# z = str(y)
# print(z.find("23"))

# index9sub[, start[, end]]) : Searches the string for a specified value and returns the position of where it was found.
y = 5472384274
z = str(y)
print(z.index("23"))
