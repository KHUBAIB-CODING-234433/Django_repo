from django.http import HttpResponse
from django.shortcuts import render
def page(request):
    return HttpResponse("hallo kya hall ha")
def home(request):
    return render(request,'index.html')
def dynamic(request,dyn):
    return HttpResponse(dyn)


     