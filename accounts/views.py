from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from .forms import StudentRegistrationForm, CompanyRegistrationForm
from students.models import StudentProfile
from companies.models import CompanyProfile

def student_register(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            StudentProfile.objects.create(user=user)
            login(request, user)
            return redirect('students:profile')
    else:
        form = StudentRegistrationForm()
    return render(request, 'accounts/student_register.html', {'form': form})

def company_register(request):
    if request.method == 'POST':
        form = CompanyRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            CompanyProfile.objects.create(user=user)
            login(request, user)
            return redirect('companies:profile')
    else:
        form = CompanyRegistrationForm()
    return render(request, 'accounts/company_register.html', {'form': form})