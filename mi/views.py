from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>Rohit sharma is the captain of mi</h1>')

def vicecaptain(request):
    return HttpResponse('<h1>Surya Kumar Yadav is the vicecaptain of mi</h1>')

