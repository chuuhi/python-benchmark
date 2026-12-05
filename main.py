# # Beneath each comment write the code and print out the result to check it works

# '''LISTS'''

# # Create a list and assign it to a variable
# my_list = [5, 4, 3, 2, 1]

# # Find the length of the list
# print(len(my_list))

# # Append an item to the list
# my_list.append(0)
# print(my_list)
# print(len(my_list))

# # Find the value of an item in the list a specific index
# print(my_list[-1])

# # Set the value of an item at a specific index
# my_list[-1] = 6
# print(my_list)

# # Check whether an item is in the list
# if 7 in my_list:
#     print(True)
# else:
#     print(False)

# # Sort the list
# my_list.sort()
# print(my_list)

# # Iterate over the list using range, printing out each element and the index
# for i in range(len(my_list)):
#     print(my_list[i], i)

# # Iterate over the list without using range, printing out each element
# for num in my_list:
#     print(num)

'''TUPLES'''

# # Create a tuple and assign it to a variable
# my_tuple = (6, 7, 8, 9)

# # Find the length of the tuple
# print(len(my_tuple))

# # Find the value of an item in the tuple a specific index
# print(my_tuple[2])

# # Check whether an item is in the tuple
# if 7 in my_tuple:
#     print(True)
# else:
#     print(False)

# # Iterate over the tuple using range, printing out each element and the index
# for i in range(len(my_tuple)):
#     print(my_tuple[i], i)

# # Iterate over the tuple without using range, printing out each element
# for num in my_tuple:
#     print(num)

'''STRINGS'''

# # Create a string and assign it to a variable
# my_string = "hello"

# # Find the length of the string
# print(len(my_string))

# # Find the value of an character in the string a specific index
# print(my_string[3])

# # Check whether an item is in the string
# if "f" in my_string:
#     print(True)
# else:
#     print(False)

# # Concatenate (add) two strings together
# new_string = my_string + " world"
# print(new_string)

# # Create an f-string
# my_f_string = f"I know how to print {new_string}!"
# print(my_f_string)

# # Split a string using .split
# my_string = " this string is spaced out "
# split_string = my_string.split()
# print(split_string)

# # Join a list of strings using .join
# print(" ".join(split_string))

# # Iterate over the string using range, printing out each character and the index
# for i in range(len(my_string)):
#     print(my_string[i], i)

# # Iterate over the string without using range, printing out each character
# for char in my_string:
#     print(char)

'''DICTIONARIES'''

# # Create a dictionary and assign it to a variable
# my_dict = {
#     "cats": 1,
#     "dogs": 2,
#     }

# # Find the length of the dictionary
# print(len(my_dict))

# # Add a new key/value pair
# my_dict["rabbits"] = 0
# print(my_dict)

# # Replace value for a given key
# my_dict["rabbits"] = 3
# print(my_dict)

# # Check whether a key is in the dictionary
# if "dogs" in my_dict:
#     print(True)
# else:
#     print(False)

# # Iterate over keys, printing each key
# for animal in my_dict:
#     print(animal)

# # Iterate over over key/value pairs using .items(), printing each key and value
# for key, value in my_dict.items():
#     print(key, value)

'''SETS'''

# # Create a set and assign it to a variable
# my_set = {1, 2, 3}

# # Find the length of the set
# print(len(my_set))

# # Add a new element
# my_set.add(4)
# print(my_set)

# # Remove an element
# my_set.discard(4)
# print(my_set)

# # Check whether a element is in the set
# if 2 in my_set:
#     print(True)
# else:
#     print(False)

# # Iterate over elements, printing each one out
# for num in my_set:
#     print(num)

'''NUMBERS'''

# # Add / subtract / multiply 2 numbers
# print(1 + 1)
# print(1 - 1)
# print(2 * 2)

# # Divide two numbers using normal (float) division
# print(2 / 2)

# # Divide two numbers using integer division
# print (2 // 2)

# # Find the modulo (remainder) of two numbers
# print(5 % 2)

# # Check whether a number is even/odd
# if 5 % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

# # Round a float down to an int
# print(int(2.9))


'''FUNCTIONS'''

# # Write a function that takes no arguments and call it
# def hello_world():
#     return "hello world!"

# print(hello_world())

# # Write a function that takes one or more arguments and call it
# def hello_name(name):
#     return f"hello {name}!"

# print(hello_name("snoopy"))

# # Write a function that returns a value. Call the function and store the return value in a variable
# def returns_value():
#     return "a value"

# value = returns_value()

# print(value)

'''LOOPS'''

# # Write a while loop
# i = 1
# while i < 6:
#     print(i)
#     i += 1

# # Write a for loop that loops a set number of times (e.g. 10 times)
# for i in range(1, 11):
#     print(i)

'''CONDITIONALS'''

# Write an if/elif/else statement
num = 5

if num == 5:
    print(True)
elif num != 5:
    print(False)
else:
    print("IDK")


# Write conditionals for the following operators:
# ==
# !=
# <
if num < 5:
    print("less than 5")
# >
if num > 5:
    print("greater than 5")
# <=
if num <= 5:
    print("less than or equal to 5")
# >=
if num >= 5:
    print("greater than or equal to 5")

'''NESTED DATA'''

# Write a nested list (a list of lists) and assign it to a variable

# Print an item at a specific position in the data structure (e.g. the item at a given row and column). HINT: row comes first, column comes second

# Iterate through the nested data structure using range

# Iterate through the nested data structure without using range 

'''REMINDER'''

# You're doing great and you got this!
