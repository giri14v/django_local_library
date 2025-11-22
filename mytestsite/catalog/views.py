from django.shortcuts import render

# Create your views here.
# catalog/views.py

from django.shortcuts import render
from django.http import HttpResponse

# Define a simple view function
def index(request):
    """View function for home page of site."""
    return HttpResponse("Hello, world! This is the catalog homepage.")
