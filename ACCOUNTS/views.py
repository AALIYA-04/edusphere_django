from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,redirect

from django.contrib.auth import login, authenticate, logout

from ACCOUNTS.form import RegisterForm, LoginForm, ProfileForm


def register(request):

    form = RegisterForm()

    if request.method=="POST":
        form=RegisterForm(request.POST)

        if form.is_valid():
            user=form.save()
            login(request,user)

            return redirect('/')

    return render(
        request,
        'register.html',
        {'form':form}
    )
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm


def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(
                username=username,
                password=password
            )

            if user is not None:

                login(request, user)

                if user.role == 'tutor':
                    return redirect('tutor_dashboard')

                elif user.role == 'student':
                    return redirect('student_dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


def student_dashboard(request):
    if request.user.role != 'student':
        return redirect('home')

    return render(request,'student_dashboard.html')

def tutor_dashboard(request):
    if request.user.role != 'tutor':
        return redirect('home')

    return render(request,'tutor_dashboard.html')
def user_logout(request):

    logout(request)

    return redirect('login')
from django.shortcuts import render, redirect


def profile(request):

    return render(
        request,
        'profile.html',
        {
            'user': request.user
        }
    )


def edit_profile(request):

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():

            form.save()

            return redirect('profile')

    else:

        form = ProfileForm(
            instance=request.user
        )

    return render(
        request,
        'edit_profile.html',
        {
            'form': form
        }
    )