# for developers to gather user information in python, we use input() method
# syntax
# input("description_for_user_inputs")
# username = input("Please enter your name:\n")
# print(f"Hello {username}! Welcome to your new Team!")

# # miniactivity
# # create 2 variables, num1 and num2 and assign values using input()
# # add the values of num1 and num2 and store the sum to a variable sum_num
# # send a cli screenshot in our google batch space
# # 

# # input() reutrn a string data type
# num1 = int(input("Enter value for num1:\n"))
# num2 = int(input("Enter value for num2:\n"))


# # "1" + "2" = "12" - without int()
# sum_num = num1 + num2
# print(f"The sum of {num1} and {num2} is {sum_num}.")

# Control Structures
# can be divided into selection and repetition control structures
# selection control allows the program to choose among the choices and run specific codes depending on the choice taken

# test_num = 75
# if else statements are used to choose between two or more code blocks depending on the condition 
# if the condition is met, if-block will trigger
# if not, else block will trigger
# if test_num >= 60:
# 	print("Test passed")

# test_num1 = 214
# if test_num1 == 224:
# 	print("Philmar")
# else:
# 	print("You'll be safe here")
# 	print("Rivermaya")

# if-else chains
# can be used to have more than 2 choices for the program
# test_num2 = int(input("Please enter a number:\n"))
# if test_num2 > 0:
# 	print("The number is positive")
# # shorthand for "else if" that can only be triggered if the if condition returns False
# elif test_num2 == 0:
# 	print("The number is zero")
# else:
# 	print("The number is negative")


# Mini activity (3 mins)
# create an if-else chain that assesses if a number is divisible by 3, 5 or 3 & 5
# if divisible by 3, print "the number is divisible by 3"
# if divisible by 5, print "the number is divisible by 5"
# if divisible by 3 & 5, print "the number is divisible by 3 and 5"
# send a cli

# test_num3 = int(input("Please enter a number:\n"))
# if test_num3 % 5 == 0 and test_num3 % 3 == 0:
# 	print("the number is divisible by 3 and 5")
# elif test_num3 % 5 == 0:
# 	print("the number is divisible by 5")
# elif test_num3 % 3 == 0:
# 	print("the number is divisible by 3")
# else:
# 	print("Not a number")

# Repetition Control Structures
# allow the program to repeat certain blocks of code given a starting condition and terminating condition
# also called as loops


# while loops are used to execute a set of statements as long as the condition is true
# i = 1
# while i<= 5:
# 	print(f"current value: {i}")
# 	i += 1

# for loop
# used to iterate over a sequence (lists, tuples)
# syntax
# for individual_element in sequence
	# code block
# fruits = ["apple","banana","cherry"]
# for indiv_fruit in fruits:
# 	print(f"current fruit is {indiv_fruit}")

print("==============")
# for loop + range()
# range method defaults to 0 as a starting value. thus, range(6) will include 0-5 values instead of 1 to 6
# syntax: range(ending point)
for x in range(6):
	print(f"current value of x is {x}")

print("==============")

# syntax: range(starting_value, ending_point)
for x in range(6,10):
	print(f"current value of x is {x}")

print("==============")

# syntax: range(start_value, end_value, step_size)
for x in range(6, 21, 2):
	print(f"current value of x is {x}")

print("==============")

# Breaks and Continues
# Breaks - are used to stop the loop
j = 1
while j < 1000:
	print(j)
	# if the value of j is 3, break statement will trigger, thus stopping the loop, regardless if the condition will return true for the next iteration
	if j == 3:
		break
	j += 1

print("==============")

# Continue - used to skip an iterattion and move to the next
k = 1
while k < 6:
	if k == 3:
		# returns the control to the beginning of the while loop and continue with the next iteration
		continue
	k += 1
	print(k)
