from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from myapp.models import *


@login_required
def homepage(req):
    return render(req,'home.html')

def signuppage(req):
    if req.method=='POST':
        full_name=req.POST.get('full_name')
        username=req.POST.get('username')
        user_type=req.POST.get('user_type')
        password=req.POST.get('password')
        confirm_password=req.POST.get('confirm_password')

        user_exist=JobModel.objects.filter(username=username).exists()

        if user_exist:
            messages.warning(req,'Username already exist')
            return redirect('signuppage')
        
        if password==confirm_password:
            JobModel.objects.create_user(
                full_name=full_name,
                username=username,
                user_type=user_type,
                password=confirm_password
            )
            messages.success(req,'Successfully created account')
            return redirect('loginpage')
        else:
            messages.warning(req,'Both password did not match')
            return redirect('signuppage')
        
    return render(req,'signup.html')

def loginpage(req):
    if req.method=='POST':
        username=req.POST.get('username')
        password=req.POST.get('password')

        user=authenticate(req,username=username,password=password)
        if user:
            login(req,user)
            messages.success(req,'Successfully loged in')
            return redirect('homepage')
        else:
            messages.warning(req,'Invalid credentials')
            return redirect('loginpage')
        
    return render(req,'login.html')

def logoutpage(req):
    logout(req)
    return redirect('loginpage')