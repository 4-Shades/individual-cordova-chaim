from django.http import HttpResponse

def index(request):
    # HttpResponse is a method to allow us to send strings back to our webpages
    return HttpResponse("Hello from views.py") 