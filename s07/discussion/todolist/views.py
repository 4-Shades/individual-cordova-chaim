from django.shortcuts import render

# from keyword is used to allow us to import specific packages either built-in in Django or we manually installed in project. It is usually paired with "import" keyword to complete the syntax for importing
# syntax: from <package> import <method/Class to be imported>
from django.http import HttpResponse

def index(request):
    # HttpResponse is a method to allow us to send strings back to our webpages
    return HttpResponse("Hello from views.py")