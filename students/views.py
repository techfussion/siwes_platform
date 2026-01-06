from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.decorators import student_required
from .models import StudentProfile, Application
from .forms import StudentProfileForm, ApplicationForm
from companies.models import Placement
from recommendations.utils import get_recommended_placements_for_student

@login_required
@student_required
def profile_view(request):
    profile = get_object_or_404(StudentProfile, user=request.user)
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('students:profile')
    else:
        form = StudentProfileForm(instance=profile)
    
    completion = profile.profile_completion_percentage()
    return render(request, 'students/profile.html', {
        'form': form,
        'profile': profile,
        'completion': completion
    })

@login_required
@student_required
def dashboard_view(request):
    applications = Application.objects.filter(student=request.user).select_related('placement__company')
    return render(request, 'students/dashboard.html', {'applications': applications})

@login_required
@student_required
def browse_placements(request):
    placements = Placement.objects.filter(is_active=True).select_related('company')
    
    # Filtering
    location = request.GET.get('location')
    industry = request.GET.get('industry')
    search = request.GET.get('search')
    
    if location:
        placements = placements.filter(location__icontains=location)
    if industry:
        placements = placements.filter(industry__id=industry)
    if search:
        placements = placements.filter(
            models.Q(title__icontains=search) | 
            models.Q(description__icontains=search)
        )
    
    from students.models import Industry as StudentIndustry
    industries = StudentIndustry.objects.all()
    
    return render(request, 'students/browse_placements.html', {
        'placements': placements,
        'industries': industries
    })

@login_required
@student_required
def apply_placement(request, placement_id):
    placement = get_object_or_404(Placement, id=placement_id)
    
    # Check if already applied
    if Application.objects.filter(student=request.user, placement=placement).exists():
        messages.warning(request, 'You have already applied to this placement.')
        return redirect('students:browse_placements')
    
    # Check if quota filled
    if placement.is_quota_filled():
        messages.error(request, 'This placement has reached its quota.')
        return redirect('students:browse_placements')
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.student = request.user
            application.placement = placement
            application.save()
            messages.success(request, 'Application submitted successfully!')
            return redirect('students:dashboard')
    else:
        form = ApplicationForm()
    
    return render(request, 'students/apply.html', {
        'form': form,
        'placement': placement
    })

@login_required
@student_required
def recommendations_view(request):
    profile = get_object_or_404(StudentProfile, user=request.user)
    recommendations = get_recommended_placements_for_student(profile)
    
    return render(request, 'students/recommendations.html', {
        'recommendations': recommendations,
        'profile': profile
    })