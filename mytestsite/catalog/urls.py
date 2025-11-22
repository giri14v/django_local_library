# catalog/urls.py

from django.urls import path
from . import views # Import the views module from the current directory

urlpatterns = [
    # This is where we will add our app-specific URL patterns later!
    # Map the empty path '' (which corresponds to /catalog/) 
    # to the index view function
    path('', views.index, name='index'),
]