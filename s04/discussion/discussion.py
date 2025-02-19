# Lists
# lists are similar to arrays in other languages such as JS in a sense that they contain a collection of data
# usually as a good practice, we use list to store similar data types inside
# syntax: var_name = [element1, elemnt2, etc.]
names = ['John','Paul','George','Ringo']
programs =  ["developer career","pi-shape","short courses"]
durations = [ 260, 180, 20 ]
truth_variables = [True, False, False, True, True]

# print the whole list
print(names)
print(programs)
print(durations)
print(truth_variables)

# it's not a good practice to store multiple data types inside a list because we don't know the relationship of one element to another if it will be done
sample_list = ["apple", 3, False, "Potato", 4, True]
print(sample_list)
print("====================")
# syntax: list_name[index]
# access the first element of the list
print(programs[0])
# access the last element
print(durations[-1])
# access a specific element in a list
print(names[1])
# error: we cannot access an element that is not existing in the list indeces
# print(names[4])

# accessing a range of indeces
# syntax: list_name[start_index : end_index]
# end_index is not included in the elements that will be accessed. use the value of last index + 1 to access the last element
print(programs[0:2]) # will print index 0 and 1

# mini-activity
	# 1. Create a list of names of 5 students
	# 2. Create a list of grades for the 5 students
	# 3. Use a loop to iterate through the lists printing in the following format: "The grade of students[index] is grades[index]"
students = ["s1","s2","s3","s4","s5"]
grades = [95,97,95,94,93] 

# len() method returns an integer data type that corresponds to the number of elements inside a list
for index in range(len(students)):
	print(f"The grade of {students[index]} is {grades[index]}\n")

# length of a list (number of elements)
print(len(students))
print(students[len(students)-1]) # access last element without using negative index

# List Manipulation
# manipulating the actual list that we have created
print("=============")
# append() method allows us to add elements in our list
# syntax: list_name.append("element_to_be_added")
programs.append('global')
print(programs)

durations.append(360)
print(durations)
# del keyword - allows us to delete a specific index in a list
# syntax: del list_name[index_to_be_deleted]
del durations[-1]
print(durations)

# membership checks
# in keyword - checks if an element is existing in our list
# syntax: element_to_check in list_name
print(20 in durations)
print("Jose" in names)

# programs[2].append("tech career program")
print("=============")
# updating values
print(programs[2]) 
programs[2] = "Elective Courses" # change the value of a specific index in the list
print(programs[2])
# programs[4] = "Joe" # we cannot update a value that is not existing in the list
# print(programs[4])

# sort a list
# sort() method allows us to arrange our list in ascending order
print(names)
names.sort()
print(names)

# Clearing out a list
# clear() method allows us to empty a list, meaning that list will no longer be containing any elements
test_list = [1,2,3,4,5]
print(test_list)
test_list.clear()
print(test_list)

# Dictionaries
# used to store data values in key:value pairs
# collection that is ordered, changeeable, and does not allow duplicates
# it can contain multiple data types
person1 = {
	"name": "John Doe",
	"age" : 28,
	"occupation" : "surfer",
	"isMarried" : True,
	"subjects" : ["Python", "Django", "AWS"]
}
# print the whole dictionary
print(len(person1))
# len() in case of dictionaries, will return the number of key:value pairs that are stored in the dictionary
# access a specific value in a dictionary
# syntax: dict_name["key"]
print(person1["name"])
# print(person1["nationality"]) # key that is not existing cannot be accessed
# keys() and values() methods allows us to display all the keys and/or all the values of the dictionary in list form
print(person1.keys())
print(person1.values())

print("=============")
# manipulating our dictionary
# adding of key:value pairs in our dict
# use of square brackets
person1["nationality"] = "Filipino"
# use of update() method, wrap the key:value pair in curly braces
person1.update({"fave_food": "sinigang"})
print(person1)

# deleting key:value pairs
# pop() method
person1.pop("fave_food") # the value of "fave_food" will be deleted along with "fave_food" key

# use of del keyword
del person1["nationality"]
print(person1)

person2 = {
	"name" : "Jane Doe",
	"age": 20
}
print(person2)
# clearing/emptying a dictionary
person2.clear()
print(person2)

person2["name"] = "Jane Doe"
person2["age"] = 20
# we can create a nested dictionary which means that we have a dictionary inside annother dictionary
classroom = {
	"s1" : person1,
	"s2" : person2
}
print(classroom)

# looping through our dictionary
for key in classroom:
	print(f"The name of {key} is {classroom[key]}")

# Functions
# are executable blocks of code that can be repeatedly executed once called 
# syntax: 
# def func_name():
# 	code block to execute

def my_greeting():
	# codes to be executed once the function is invoked
	print("Hello World!")

# how we can call/invoke a basic function
my_greeting()

# functions with parameters
# parameters are the blueprint that servs as the variable to contain the argument when the function is called
def greet_user(username):
	print(f"Hello {username}")

# arguments are the actual values we send when we call/invoke the function
# greeting = greet_user("My Marilag")
# print(greeting)

# return statement - allows us to return a specific value to the line where the function is called
def sum_num(num1, num2):
	return num1 + num2

total = sum_num(1, 2)
print(total)

# lambda functions
# is an anonymous function that can be used for simple callbacks
# lambda function is like every functions in Python except it is expressed in one line
# syntax:
# variable_name = lambda parameter : expression/line of code
greeting = lambda person : f"hello {person}"
print(greeting("Elsie"))
print(greeting("Maris"))
print(greeting("Anthony"))

# lambda functions can accommodate as many parameters as possible however, it can only have 1 expression / executable line of code

mult = lambda a, b : a * b
print(mult(5,6))
print(mult(30,100))