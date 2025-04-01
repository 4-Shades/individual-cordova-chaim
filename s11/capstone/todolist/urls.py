from django.urls import path

# from every file where urls.py is, we will look for a file that has a name "views"
from . import views

app_name = "todolist"

# the path() can receive four arguments
# we'll focus on the two arguments that are required
# "route" argument and "view" argument where we can look for the specific response when the user access the specified route
urlpatterns = [
    path('', views.index, name='index'),
    path('register', views.register_view, name='register'),
    path('change_password', views.change_password, name='change_password'),
    path('login', views.login_view, name='login'),
    path('logout', views.logout_view, name='logout'),
    path('add_task', views.add_task, name='add_task'),
    path('add_event', views.add_event, name='add_event'),
    path('update_profile', views.update_profile, name='update_profile'),
    path('todoitem/<int:todoitem_id>/', views.todoitem, name='viewtodoitem'),
    path('<int:todoitem_id>/edit', views.update_task, name='update_task'),
    path('<int:todoitem_id>/delete', views.delete_task, name='delete_task'),
    path('events/<int:event_id>/', views.event, name='viewevent'),
] 
