class Camper():
	# properties that all Car objects must have are defined in a method called init
	# any number of parameters to . __init__() can be passed but the first parameter should always be the "self" parameter
	# when a class is instantiated, the instance is automatically passed to the self parameter
	def __init__ (self, name, batch, course_type):
		self._name = name
		self._batch = batch
		self._course_type = course_type

	# methods
	# methods are just like regular python functions but they are nested inside classes which can be implemented oonce instantiated
	# we always have to provide the "self" parameter even if we won't be passing any parameters in the methods
	def career_track(self):
		print(f"Currently enrolled in the {self._course_type}")

	def info(self):
		print(f"My name is {self._name} of batch {self._batch}")

zuitt_camper = Camper("Alan", 100, "python short course")
print(f"Camper Name: {zuitt_camper._name}")
print(f"Camper Batch: {zuitt_camper._batch}")
print(f"Camper Course: {zuitt_camper._course_type}")
zuitt_camper.info()
zuitt_camper.career_track()

