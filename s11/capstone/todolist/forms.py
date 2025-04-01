from django import forms
from django.utils import timezone
# create different classes of the forms that we want to process
class RegisterForm(forms.Form):
    username = forms.CharField(label='Username', max_length=20)
    first_name = forms.CharField(label='First Name', max_length=20)
    last_name = forms.CharField(label='Last Name', max_length=20)
    password = forms.CharField(label='Password', max_length=20)
    email = forms.EmailField(label='Email')
    confirm_password = forms.CharField(label='Confirm Password', max_length=20)


class LoginForm(forms.Form):
    username = forms.CharField(label='Username', max_length=20)
    password = forms.CharField(label='Password', max_length=20)

class AddTaskForm(forms.Form):
    task_name = forms.CharField(label='Task Name', max_length=50)
    description = forms.CharField(label='Description', max_length=200)

class AddEventForm(forms.Form):
    event_name = forms.CharField(label='Event Name', max_length=50)
    description = forms.CharField(label='Description', max_length=200)
    # status = forms.CharField(label='Status', max_length=20)
    # event_date = forms.DateTimeField(label='Event Date', initial=timezone.now)

class UpdateTaskForm(forms.Form):
    task_name = forms.CharField(label='Task Name', max_length=50)
    description = forms.CharField(label='Description', max_length=200)
    status = forms.CharField(label='Status', max_length=50)

class UpdateProfileForm(forms.Form):
    first_name = forms.CharField(label='First Name', max_length=20)
    last_name = forms.CharField(label='Last Name', max_length=20)
    password = forms.CharField(label='Password', max_length=20)
    confirm_password = forms.CharField(label='Confirm Password', max_length=20)
