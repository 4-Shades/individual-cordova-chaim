from django.shortcuts import render
# from keyword is used to allow us to import specific packages either built-in in Django or we manually installed in project. It is usually paired with "import" keyword to complete the syntax for importing
# syntax: from <package> import <method/Class to be imported>
from django.http import HttpResponse
# from django.template import loader
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.forms.models import model_to_dict

from .models import ToDoItem

def index(request):
    todoitem_list = ToDoItem.objects.all()
    context = { 
        "todoitem_list": todoitem_list,
        "user": request.user
    }
    return render(request, "djangopractice/index.html", context)

def todoitem(request, todoitem_id):
    todoitem = model_to_dict(ToDoItem.objects.get(pk=todoitem_id))
    return render(request, "djangopractice/todoitem.html", todoitem) 


def register(request):


    users = User.objects.all()
    is_user_registered = False
    context = {
        "is_user_registered": is_user_registered,
    }

    for indiv_user in users:
        if indiv_user.username == "johndoe":
            is_user_registered = True
            break     

    if is_user_registered == False:

        user = User()
        user.username = "johndoe"
        user.first_name = "John"
        user.last_name = "Doe"
        user.email = "john@gmail.com"
        user.set_password("john1234")
        user.is_staff = False
        user.is_active = True
        user.save()
        context = {
            "first_name": user.first_name,
            "last_name": user.last_name,
        }

    return render(request, "djangopractice/register.html", context)

def change_password(request):


    is_user_authenticated = False

    context = {
        "is_user_authenticated": is_user_authenticated
    }

    user = authenticate(username="johndoe", password="john1234")
    print(user)

    if user is not None:
        authenticated_user = User.objects.get(username="johndoe")
        authenticated_user.set_password("johndoe1")
        authenticated_user.save()
        is_user_authenticated = True
    
    return render(request, "djangopractice/change_password.html", context)

def login_view(request):
    is_user_authenticated = False

    

    username = "johndoe"
    password = "johndoe1"
    user = authenticate(username=username, password=password)
    
    print(user)
    
    if user is not None:
        login(request, user)
        is_user_authenticated = True
        context = {
        "is_user_authenticated": is_user_authenticated
        }
        return redirect("index")
    else:
        return(request, "djangopractice/login.html", context)

def logout_view(request):
    logout(request)
    return redirect("index")

