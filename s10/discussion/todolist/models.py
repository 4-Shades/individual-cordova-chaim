from django.db import models
from django.contrib.auth.models import User

# Models
# each model is represented by a class that subclasses django.db.models.Model
# CharField is a field subclass that can be found inside the "models" package
# DateTimeField is also a subclass that sets the field to be in date-time format
# max_length sets the maximum number of characters that the field could have
# default sets a default value to a field if the value is not set when stored in the database
class ToDoItem(models.Model):
	task_name = models.CharField(max_length = 50)
	description = models.CharField(max_length = 200)
	status = models.CharField(max_length = 50, default = "pending")
	date_created = models.DateTimeField('date created')
	# link a foreign key id to a user who created the task
	user = models.ForeignKey(User, on_delete=models.CASCADE, default="")
