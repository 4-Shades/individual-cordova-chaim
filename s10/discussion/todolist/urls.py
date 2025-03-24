from django.urls import path

# from every file where urls.py is, we will look for a file that has a name "views"
from . import views

app_name = "todolist"

# the path() can receive four arguments
# we'll focus on the two arguments that are required
# "route" argument and "view" argument where we can look for the specific response when the user access the specified route
urlpatterns = [
    path('', views.index, name='index'),
    # <int:todoitem_id>/ = allows us to create a dynamic link where the todoitem_id is provided
    path('<int:todoitem_id>/', views.todoitem, name='viewtodoitem'),
    # /todolist/register
    path('register', views.register, name='register'),
    # /todolist/change_password
    path('change_password', views.change_password, name='change_password'),
    # /todolist/login
    path('login', views.login_view, name='login'),
    # /todolist/logout
    path('logout', views.logout_view, name='logout'),

] 
