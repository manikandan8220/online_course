from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from .models import StudentProfile, InstructorProfile

def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = form.cleaned_data['role']  # temporarily store role
            user.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def dashboard_view(request):
    try:
        student_profile = request.user.studentprofile
        return render(request, 'student_dashboard.html')
    except StudentProfile.DoesNotExist:
        return render(request, 'instructor_dashboard.html')

@login_required
def profile_view(request):
    return render(request, 'profile.html')

# home
from django.shortcuts import render
def home(request):
    return render(request, 'home.html')

# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! You can login now.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


from django.shortcuts import render
def dashboard(request):
    return render(request, 'dashboard.html')  
def signup(request):
    return render(request, 'registration/signup.html') 
def profile(request):
    return render(request, 'profile.html')
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'registration/login.html')
