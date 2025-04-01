from django.shortcuts import render, redirect, get_object_or_404
# from keyword is used to allow us to import specific packages either built-in in Django or we manually installed in project. It is usually paired with "import" keyword to complete the syntax for importing
# syntax: from <package> import <method/Class to be imported>
from django.http import HttpResponse
# from django.template import loader
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.forms.models import model_to_dict

from django.utils import timezone

# Local imports
from .models import ToDoItem, Events
from .forms import RegisterForm, LoginForm, AddTaskForm, UpdateTaskForm, AddEventForm, UpdateProfileForm

def index(request):
    # retrieves all objects in ToDoItem Table that belongs to the authenticated user
    todoitem_list = ToDoItem.objects.filter(user_id=request.user.id)
    event_list = Events.objects.filter(user_id=request.user.id)
    context = { 
        "todoitem_list": todoitem_list,
        "event_list": event_list,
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


def todoitem(request, todoitem_id):
    # get_object_or_404 retrieves a specific object and if it finds nothing, it will throw a 404 response
    todoitem = get_object_or_404(ToDoItem, pk=todoitem_id)
    # instead of creating a context, we can try to send the dictionary directly to our template
    return render(request, "todolist/todoitem.html", model_to_dict(todoitem)) 


    # # %s = will serve as the placeholder since we are going to render a dynamic syntax/string
    # response = "You are viewing the details of %s"
    # # todoitem_id that will 
    # return HttpResponse(response % todoitem_id)

def event(request, event_id):
    event = get_object_or_404(Events, pk=event_id)
    return render(request, "todolist/event.html", model_to_dict(event))

def register_view(request):

    users = User.objects.all()
    is_user_registered = False
    context = {
        "is_user_registered": is_user_registered,
    }

    # for indiv_user in users:
    #     if indiv_user.username == "johndoe":
    #         is_user_registered = True
    #         break     
    
    if request.method == "POST":
        
        form = RegisterForm(request.POST)

        if form.is_valid() == False:
            print(form.errors)
            form = RegisterForm()
            print(form.is_valid(), request.method)
        
        else:
            # filter the information from the form, and only get the necessary data
            # username = form.cleaned_data["username"]
            # for indiv_user in users:
            #     if indiv_user.username == username:
            #         is_user_registered = True
            #         break
            print("hi")
            
            if is_user_registered == False:

                # Instantiate a new User object
                # this model does not allow for any duplicates
                # set the values for the fields of our user object
                user = User()
                user.username = form.cleaned_data["username"]
                user.first_name = form.cleaned_data["first_name"]
                user.last_name = form.cleaned_data["last_name"]
                user.email = form.cleaned_data["email"]
                # set_password() is used to hash the password using Django's authentication 
                # framework
                user.set_password(form.cleaned_data["password"])
                password = form.cleaned_data["password"]
                confirm_password = form.cleaned_data["confirm_password"]
                user.is_staff = False
                user.is_active = True

                print(password==confirm_password)
                if password != confirm_password:
                    context = {
                        "error": True
                    }
                    return redirect("todolist:register")
                else:
                    # we have added new fields that is relevant to what we 
                    # need in our application
                    for indiv_user in users:
                        if indiv_user.username != user.username:
                            # saving mechanism if we want to register a user in our database
                            user.save()
                            is_user_registered = True
                            context = {
                                "first_name": user.first_name,
                                "last_name": user.last_name,
                                "username": user.username,
                                "email": user.email,
                                "password": password,
                            }
                            break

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
    context = {}

    # if this is a POST request
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid() == False:
            form = LoginForm()
        
        else:
            # filter the information from the form, and only get the necessary data
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(username=username, password=password)

            context = {
                "username": username,
                "password": password
            }

            if user is not None:
                login(request, user)
                return redirect("todolist:index")
            
            else:
                context = {
                    "error": True
                }

    return render(request, "todolist/login.html", context)
def logout_view(request):
    logout(request)
    return redirect("todolist:index")


def add_task(request):

    context = {}

    if request.method == "POST":
        form = AddTaskForm(request.POST)

        if form.is_valid() == False:
            form = AddTaskForm()

        else:
            task_name = form.cleaned_data["task_name"]
            description = form.cleaned_data["description"]
            
        # checks the database if a task already exists
        # by default the "filter" method searches for records that are case sensitive
        duplicates = ToDoItem.objects.filter(task_name=task_name)

            # if todoitem does not contain any duplicates
        if not duplicates:
            # creates an object based on the "ToDoItem" model and saves the record in the database
            ToDoItem.objects.create(
                task_name=task_name,
                description=description,
                date_created=timezone.now(),
                user_id = request.user.id
            )
            return redirect("todolist:index")
        else:
            context = {
                "error": True
            }
    return render(request, "todolist/add_task.html", context)

def update_task(request, todoitem_id):
    todoitem = ToDoItem.objects.filter(pk=todoitem_id)

    context = {
        'user': request.user,
        'todoitem_id': todoitem_id,
        'task_name': todoitem[0].task_name,
        'description': todoitem[0].description,
        'status': todoitem[0].status,
    }

    if request.method == "POST":
        form = UpdateTaskForm(request.POST)

        if form.is_valid() == False:
            form = UpdateTaskForm()
        else:
            task_name = form.cleaned_data["task_name"]
            description = form.cleaned_data["description"]
            status = form.cleaned_data["status"]

            if todoitem:
                # change the field of the found object with the data from the form
                todoitem[0].task_name = task_name
                todoitem[0].description = description
                todoitem[0].status = status
                todoitem[0].save()
                return redirect("todolist:index")
            else:
                context = {
                    "error": True
                }
        

    return render(request, 'todolist/update_task.html', context)

def delete_task(request, todoitem_id):
    todoitem = ToDoItem.objects.filter(pk=todoitem_id).delete()
    return redirect("todolist:index")

def add_event(request):
    context = {}

    if request.method == "POST":
        form = AddEventForm(request.POST)

        if form.is_valid() == False:
            form = AddEventForm()

        else:
            event_name = form.cleaned_data["event_name"]
            description = form.cleaned_data["description"]
            
        # checks the database if a task already exists
        # by default the "filter" method searches for records that are case sensitive
        duplicates = Events.objects.filter(event_name=event_name)
            # if todoitem does not contain any duplicates
        if not duplicates:
            # creates an object based on the "ToDoItem" model and saves the record in the database
            Events.objects.create(
                event_name=event_name,
                description=description,
                event_date=timezone.now(),
                user_id = request.user.id
            )
            return redirect("todolist:index")
        else:
            context = {
                "error": True
            }
    return render(request, "todolist/add_event.html", context)

def update_profile(request):
    context = {}
    user = User.objects.filter(pk=request.user.id)
    user = user[0]
    print(user.username,user.password,request.user.id) 
    is_user_authenticated = False

    # user = authenticate(username=user[0].username, password=user[0].password)
    # print(user)

    if request.method == "POST":
        form = UpdateProfileForm(request.POST)

        if form.is_valid() == False:
            form = UpdateProfileForm()
            
        
        elif user is not None:
            

            user.first_name = form.cleaned_data["first_name"]
            user.last_name = form.cleaned_data["last_name"]
           
            password = form.cleaned_data["password"]
            confirm_password = form.cleaned_data["confirm_password"]

            if password != confirm_password:
                context = {
                    "error": True
                }
                return redirect("todolist:update_profile")
            else:
                user.set_password(password)
                user.save()
                updated_user = authenticate(username=user.username, password=password)
                if updated_user is not None:
                    login(request, updated_user)
                    return redirect("todolist:index")
                else:
                    context = {
                        "error": True
                    }
                is_user_authenticated = True
                context = {
                    "is_user_authenticated": is_user_authenticated,
                }
        else:
            context = {
                "form.errors": form.errors
            }    
    return render(request, "todolist/update_profile.html", context)
