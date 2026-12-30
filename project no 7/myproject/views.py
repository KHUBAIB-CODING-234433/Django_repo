from django.http import HttpResponse
from django.shortcuts import render
def home(request):
    return HttpResponse("hallo kya hall ha")
def aboutus(request):
    return render(request,'index.html')