from django.shortcuts import render
# from keyword is used to allow us to import specific packages either built-in in Django or we manually installed in project. It is usually paired with "import" keyword to complete the syntax for importing
# syntax: from <package> import <method/Class to be imported>
from django.http import HttpResponse
# from django.template import loader

# Local imports
from .models import ToDoItem

def index(request):
    # retrieves all objects in ToDoItem Table
    todoitem_list = ToDoItem.objects.all()
    context = { 'todoitem_list': todoitem_list}
    return render(request, 'todolist/index.html', context)

    # only stores the tas_names of each object
    # output = ', '.join([todoitem.task_name for todoitem 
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
    # %s = will serve as the placeholder since we are going to render a dynamic syntax/string
    response = "You are viewing the details of %s"
    # todoitem_id that will 
    return HttpResponse(response % todoitem_id)