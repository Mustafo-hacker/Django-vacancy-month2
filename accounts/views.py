from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import make_password

# Create your views here.
def register_view(request):
    if request.method == 'GET':
        return render(request, 'register.html')
    elif request.method == 'POST':
        username = request.POST.get('username', None)
        email = request.POST.get('email', None)
        password = request.POST.get('password', None)
        password2 = request.POST.get('password2', None)
    
    if not username or not email or not password:
        return render(request, 'register.html', context={
            'username': username,
            "email": email,
            'error': 'Please full all fields'
        })
    if password != password2:
        return render(request, 'register.html', context={
            'username': username,
            'error': 'Passwords do not match !'
        })
    if User.objects.filter(username=username).exists():
        return render(request, 'register.html', context={
            'email': email,
            'error': 'This user is already exists'
        })

    hash_password = make_password(password=password)
    user = User(username=username, email=email, password=hash_password)
    user.save()

    return redirect("login")


def login_view(request):
    if request.method == 'GET':
        return render(request, 'login.html')
    elif request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            return render(request, 'login.html', {
                'username': username,
                'error': 'All fields are required!'
            })

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('/') 

        return render(request, 'login.html', {
            'username': username,
            'error': "User or password is incorrect!"
        })


def logout_view(request):
    try:
        logout(request)
        return redirect('login')
    except Exception as err:
        return HttpResponse(str(err))