from django.http import HttpResponse 
from django.shortcuts import render

def aboutUs(request):
    return HttpResponse("This is my about page")
def home(request):
    return render(request,'index.html')