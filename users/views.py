from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import User_tb

from django.contrib.auth.decorators import login_required
def signup_view(request):

        if request.method == 'POST':

            username = request.POST.get('username')

            email = request.POST.get('email')

            password = request.POST.get('password')

            role = request.POST.get('role')

            user = User_tb.objects.create_user(
                username=username,
                email=email,
                password=password,
                role=role
            )

            login(request, user)

            return redirect('/')

        return render(request, 'users/signup.html')


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/dashboard/')
     

    return render(request, 'users/login.html')

@login_required
def dashboard_view(request):

    return render(
        request,
        'users/dashboard.html'
    )


def logout_view(request):

    logout(request)

    return redirect('/login/')