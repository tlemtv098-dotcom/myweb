from django.shortcuts import render
from django.http import HttpResponse
from myapp.models import Person

def  index(request):
    return render(request, "index.html")
def about(request):
    return render (request,"about.html") 
def contact(request):
    return render (request,"contact.html") 
def person(request):
    all_person = Person.objects.all()
    return render (request,"person.html",{'all_person' : all_person})