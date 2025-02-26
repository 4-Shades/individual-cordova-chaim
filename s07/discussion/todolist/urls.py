from django.urls import path

# from every file where urls.py is, we will look for a file that has a name "views"
from . import views

# the path() can receive four arguments
# we'll focus on the two arguments that are required
# "route" argument and "view" argument where we can look for the specific response when the user access the specified route
urlpatterns = [
    path('', views.index, name='index')
]

