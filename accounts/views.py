from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.

def register(request):
    if request.method=='POST':
        username=request.POST["username"]
        password=request.POST["password"]

        if User.objects.filter(username=username).exists():
            messages.error(request,"username already exist")
            return redirect(register)


        user=User.objects.create(
            username=username,
            password=make_password(password)
        )
        messages.success(request, "Registration successful. Please login.")
        return redirect('login')
    return render(request,"register.html")
def user_login(request):
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST['password']

        user=authenticate(username=username,password=password)
        if user:
            login(request,user)
            return redirect('dashboard')
        else:
            messages.error(request,"Invalid user name or password")
    return render(request,"login.html")


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def user_logout(request):
    logout(request)
    return redirect('login')
