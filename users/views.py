from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import AbstractUser
from .forms import CustomUserRegisterForm

def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('Django:student_list')
        else:
            messages.error(request, 'invalig username or password')
    else:
        form = AuthenticationForm()
    
    return render(request, 'users/login_user.html', {'form':form})


def logout_user(request):
    logout(request)
    return redirect('users:login_user')


def register_user(request):
    if request.method == 'POST':
        form = CustomUserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            
            raw_password = form.cleaned_data['password1']
            username = form.cleaned_data['username']
            user = authenticate(request, username=username, password=raw_password)
            if user is not None:
                login(request, user)
                messages.success(request, 'you are logged in')
                return redirect('Django:student_list')
    else:
        form = CustomUserRegisterForm()
        
    return render(request, 'users/register_user.html', {'form':form})