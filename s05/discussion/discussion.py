# Classes
# serve as blueprints to describe the concept of objects in programming.
# each object has characteristics and behaviors which are called properties and methods respectively
# how to create classes / syntax
# class Class_Name():
	# properties and methods
class Car():
	# properties that all Car objects must have are defined in a method called init
	# any number of parameters to . __init__() can be passed but the first parameter should always be the "self" parameter
	# when a class is instantiated, the instance is automatically passed to the self parameter
	def __init__ (self, brand, model, manucfactured_date):
		self.brand = brand
		self.model = model
		self.manucfactured_date = manucfactured_date

		self.fuel = "Gasoline"
		self.fuel_level = 0

	# methods
	# methods are just like regular python functions but they are nested inside classes which can be implemented oonce instantiated
	# we always have to provide the "self" parameter even if we won't be passing any parameters in the methods
	def fill_fuel(self):
		print(f"Current fuel level is {self.fuel_level}")
		print(f"Filling up the gas tank")
		self.fuel_level = 100
		print(f"New fuel is {self.fuel_level}") 
# creating a new instance is done by creating a variable and storing the init constructor inside the variable with provided arguments
new_car = Car("Nissan", "GT-R", 2019)
# new_car.brand is the same as self.brand
# printing / accessing the whole instance will result into the pointer memory address of the instance
print(new_car)
# displaying of attributes in the instance
# dot notation in accessing the properties
print(f"My new car is {new_car.brand} {new_car.manucfactured_date}")

# call the methods of the instance
# we also use the dot notation in terms of calling out the methods in the class instance
# syntax: class_instance_name.method_name() 
new_car.fill_fuel()

# Fundamentals of OOP
# 4 pillars 
# Encapsulation
# Inheritance
# Abstraction
# Polymorphism

# Encapsulation
# wrappping up the attributes and code acting on the methods together as a single unit

class Person():
	def __init__(self):
		# underscore (_) in properties means that the property is protected and should not be accessed directly in its class instance
		# should only be manipulated through the use of its setter and getter methods
		self._name = "John Doe"
		self._age = 0
	# setters
	# methods which have specific use - to change/manipulate the value of the property it is assigned to
	def set_name(self, name):
		self._name = name
	def set_age(self, age):
		self._age = age
	# getters
	# methods which have specific use - to retrieve the value of the property it is assigned to
	def get_name(self):
		print(f"Name of the person is {self._name}")
	def get_age(self):
		print(f"Age of the person is {self._age}")

p1 = Person()
# print(p1._name) returns an error since we don't have "name" property in our class

# if we have both setters and getters, it means that we are allowed to change the value of the property 

# if we don't have setters and we only have getters, it means that we cannot change the value of property, but we can retrieve it

# if we only have setters and don't have getters, it means that the property is strictly private but can be manipulated

# if we don't have both, that means that the value is innate and cannot be retrieved nor changed
p1.get_name()
p1.set_name("Joe Smith")
p1.get_name()
# miniact
# create an age property with its setter and getter to get the code below running
p1.get_age()
p1.set_age(12)
p1.get_age()
# 

# Inheritance
# transfer of properties and methods from one parent class to another
# syntax : class Child_class_name(Parent_class_name):
class Employee(Person):
	def __init__(self, employee_id):
		# can be used to invoke immediate parent class constructor
		super().__init__()
		self._employee_id = employee_id
	# getter
	def get_emp_id(self):
		print(f"This person's employee id is {self._employee_id}")
	# setter
	def set_emp_id(self, employee_id):
		self._employee_id = employee_id

	def get_details(self):
		print(f"{self._employee_id} belongs to {self._name}")
class Student(Person):
	def __init__(self, student_id, student_program, yr_lvl):
		# can be used to invoke immediate parent class constructor
		super().__init__()
		self._student_id = student_id
		self._student_program = student_program
		self._yr_lvl = yr_lvl
	# setters
	# methods which have specific use - to change/manipulate the value of the property it is assigned to
	def set_student_id(self, student_id):
		self._student_id = student_id
	def set_student_program(self, student_program):
		self._student_program = student_program
	def set_yr_lvl(self, yr_lvl):
		self._yr_lvl = yr_lvl
	# getters
	# methods which have specific use - to retrieve the value of the property it is assigned to
	def get_student_id(self):
		print(f"Student id is {self._student_id}")
	def get_student_program(self):
		print(f"Program of the student is {self._student_program}")
	def get_student_program(self):
		print(f"Year level of the student is {self._yr_lvl}")

	def get_details(self):
		print(f"{self._student_id} belongs to {self._name}, {self._student_program} {self._yr_lvl}")
emp1 = Employee("001")
emp1.get_details()
# inherited methods
emp1.get_name()
emp1.set_name("Bob Doe")
emp1.get_name()

# 5 min
# student class (child) from Person class
# test cases
student1 = Student("stdt-001","Computer Science", 1)
student1.set_name("Brandon Smith")
student1.set_age(18)
student1.get_details()

# Polymorphism
# a child class that takes a differreent implementaion of the inherited methods from the parent class
# parent's class methods have an original implementation that takes a different form when implemented in the child class

# Implementation using Function & objects
class Admin():
	def is_admin(self):
		print(True)
	def user_type(self):
		print("Admin User")

class Customer():
	def is_admin(self):
		print(False)
	def user_type(self):
		print("Regular User")

def test_function(obj):
	obj.is_admin()
	obj.user_type()

user_admin = Admin()
user_client = Customer()
test_function(user_admin)
test_function(user_client)

# classes/objects and methods
class TeamLead():
	def occupation(self):
		print("Team Lead")
	def hasAuth(self):
		print(True)

class TeamMember():
	def occupation(self):
		print("Team Member")
	def hasAuth(self):
		print(False)

tl1 = TeamLead()
tm1 = TeamMember()
print("=====================")
for person in (tm1, tl1):
	person.occupation()
	person.hasAuth()

# using inheritance
# we can only redefine the methods that need to be redefined and keep the methods that don't need to have a diffferent implementation
class Zuitt():
	def tracks(self):
		print("we are currently offering 3 courses: tech-career, pi-shape, and short courses")
	def num_of_hours(self):
		print("Learn web development in 360 hours")

class Developer_Career(Zuitt):
	def num_of_hours(self):
		print("Learn web development in 240 hours")

class Pi_Shaped(Zuitt):
	def num_of_hours(self):
		print("Learn web development in 140 hours")

class Short_Courses(Zuitt):
	def num_of_hours(self):
		print("Learn web development in 20 hours")

course1 = Developer_Career()
course2 = Pi_Shaped()
course3 = Short_Courses()

course1.tracks()
for course in (course1,course2,course3):
	course.num_of_hours()

# abstraction
# abstract class can be considered as blueprint of other classes
# by default, Python has no abstract classes implementation
# it comes with module that's called ABC (Abstract Base Classes)
from abc import ABC, abstractclassmethod
# abstract class
class Polygon(ABC):
	# abstract method
	@abstractclassmethod
	def print_num_of_sides(self):
		# denotes that the method has no implementation and must be reimplemented in the child classes
		pass

class Triangle(Polygon):
	def __init__(self):
		super().__init__()
	# this child class has to reimplement the abstract method inherited from the parent class
	def print_num_of_sides(self):
		print(f"this polygon has 3 sides")

class Pentagon(Polygon):
	def __init__(self):
		super().__init__()
	def print_num_of_sides(self):
		print(f"this polygon has 5 sides")

shape1 = Triangle()
shape2 = Pentagon()
shape1.print_num_of_sides()
shape2.print_num_of_sides()
