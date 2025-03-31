from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
class ToDoItem(models.Model):
	task_name = models.CharField(max_length = 50)
	description = models.CharField(max_length = 200)
	status = models.CharField(max_length = 50, default = "pending")
	date_created = models.DateTimeField('date created')
	# link a foreign key id to a user who created the task
	user = models.ForeignKey(User, on_delete=models.CASCADE, default="")

class Events(models.Model):
    event_name = models.CharField(max_length = 50)
    description = models.CharField(max_length = 200)
    status = models.CharField(max_length = 50, default = "pending")
    date_created = models.DateTimeField('date created', default=timezone.now)
    # link a foreign key id to a user who created the task
    user = models.ForeignKey(User, on_delete=models.CASCADE, default="")