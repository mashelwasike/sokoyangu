from django.contrib.auth import authenticate,login,logout
from . forms import *
from django.shortcuts import render,redirect

def registration(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            return redirect('register')
    else:
        form = CustomUserForm()
    return render(request,'register.html')