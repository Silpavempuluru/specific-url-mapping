from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>King kohli is the captain of rcb</h1>')

def vicecaptain(request):
    return HttpResponse('<h1>Rajit Patidar is the vicecaptain of rcb</h1>')
