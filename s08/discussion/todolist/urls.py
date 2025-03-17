from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

# from every file where urls.py is, we will look for a file that has a name "views"
from . import views

# the path() can receive four arguments
# we'll focus on the two arguments that are required
# "route" argument and "view" argument where we can look for the specific response when the user access the specified route
urlpatterns = [
    path('', views.index, name='index'),
    # <int:todoitem_id>/ = allows us to create a dynamic link where the todoitem_id is provided
    path('<int:todoitem_id>/', views.todoitem, name='viewtodoitem')
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
