from django.shortcuts import render

# Create your views here.
def base(request):
    return render(request,'base.html')
    
def home(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

def courses(request):
    return render(request,'courses.html')

def login(request):
    return render(request,'login.html')

def contact(request):
    return render(request,'contact.html')