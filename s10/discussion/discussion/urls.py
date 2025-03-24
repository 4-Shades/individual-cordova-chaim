"""
URL configuration for discussion project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
	# the include() allows us to reference other URL config. Whenever Django encounters include(), it chops off part of the URL matched to that point and send the remaining string to the included URLconfig
	# /todolist/ - the base url to access endpoint located at todolist.urls
    path('todolist/', include('todolist.urls')),
    path('admin/', admin.site.urls),
]
