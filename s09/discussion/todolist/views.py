from django.shortcuts import render
# from keyword is used to allow us to import specific packages either built-in in Django or we manually installed in project. It is usually paired with "import" keyword to complete the syntax for importing
# syntax: from <package> import <method/Class to be imported>
from django.http import HttpResponse
# from django.template import loader
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.forms.models import model_to_dict

# Local imports
from .models import ToDoItem

def index(request):
    # retrieves all objects in ToDoItem Table
    todoitem_list = ToDoItem.objects.all()
    context = { 
        "todoitem_list": todoitem_list,
        "user": request.user
    }
    return render(request, "todolist/index.html", context)

    # only stores the tas_names of each object
    # output = ", ".join([todoitem.task_name for todoitem 
    #                     in todoitem_list])
    
    # loader.get_template() will seaerch for a specific 
    # template, starting from the "templates" folder
    # HttpResponse is a method to allow us to send strings back to our webpages
    # return HttpResponse("Hello from views.py")

#Miniactivity
# create a function "todoitem" that will accept request and todoitem_id parameters
# inside the function create a response variable that has the value "You are viewing the details of %s" 
# return response % todoitem_id using HttpResponse
def todoitem(request, todoitem_id):
    todoitem = model_to_dict(ToDoItem.objects.get(pk=todoitem_id))
    return render(request, "todolist/todoitem.html", todoitem) 
    # # %s = will serve as the placeholder since we are going to render a dynamic syntax/string
    # response = "You are viewing the details of %s"
    # # todoitem_id that will 
    # return HttpResponse(response % todoitem_id)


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

        # Instantiate a new User object
        # this model does not allow for any duplicates
        user = User()
        # set the values for the fields of our user object
        user.username = "johndoe"
        user.first_name = "John"
        user.last_name = "Doe"
        user.email = "john@gmail.com"
        # set_password() is used to hash the password using Django's authentication 
        # framework
        user.set_password("john1234")
        # we have added new fields that is relevant to what we 
        # need in our application
        user.is_staff = False
        user.is_active = True
        # saving mechanism if we want to register a user in our database
        user.save()
        context = {
            "first_name": user.first_name,
            "last_name": user.last_name,
        }

    return render(request, "todolist/register.html", context)

def change_password(request):


    is_user_authenticated = False

    user = authenticate(username="johndoe", password="john1234")
    print(user)

    if user is not None:
        authenticated_user = User.objects.get(username="johndoe")
        authenticated_user.set_password("johndoe1")
        authenticated_user.save()
        is_user_authenticated = True
    context = {
        "is_user_authenticated": is_user_authenticated
    }
    return render(request, "todolist/change_password.html", context)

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
        return(request, "todolist/login.html", context)

def logout_view(request):
    logout(request)
    return redirect("index")

