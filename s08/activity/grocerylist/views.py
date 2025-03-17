from django.shortcuts import render
# from keyword is used to allow us to import specific packages either built-in in Django or we manually installed in project. It is usually paired with "import" keyword to complete the syntax for importing
# syntax: from <package> import <method/Class to be imported>
from django.http import HttpResponse
# from django.template import loader

# Local imports
from .models import GroceryItem

def index(request):
    # retrieves all objects in ToDoItem Table
    groceryitem_list = GroceryItem.objects.all()
    context = { 'groceryitem_list': groceryitem_list}
    return render(request, 'grocerylist/index.html', context)

def groceryitem(request, groceryitem_id):
    response = "You are viewing the details of %s"
    return HttpResponse(response % groceryitem_id)