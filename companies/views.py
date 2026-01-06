from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.decorators import company_required
from .models import CompanyProfile, Placement
from .forms import CompanyProfileForm, PlacementForm
from students.models import Application

@login_required
@company_required
def profile_view(request):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    if request.method == 'POST':
        form = CompanyProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('companies:profile')
    else:
        form = CompanyProfileForm(instance=profile)
    
    return render(request, 'companies/profile.html', {'form': form, 'profile': profile})

@login_required
@company_required
def dashboard_view(request):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    placements = Placement.objects.filter(company=profile).prefetch_related('applications')
    
    placement_stats = []
    for p in placements:
        placement_stats.append({
            'placement': p,
            'total_applications': p.applications.count(),
            'applied': p.applications.filter(status='applied').count(),
            'shortlisted': p.applications.filter(status='shortlisted').count(),
            'accepted': p.applications.filter(status='accepted').count(),
        })
    
    return render(request, 'companies/dashboard.html', {
        'profile': profile,
        'placement_stats': placement_stats
    })

@login_required
@company_required
def create_placement(request):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    if request.method == 'POST':
        form = PlacementForm(request.POST)
        if form.is_valid():
            placement = form.save(commit=False)
            placement.company = profile
            placement.save()
            messages.success(request, 'Placement created successfully!')
            return redirect('companies:dashboard')
    else:
        form = PlacementForm()
    
    return render(request, 'companies/create_placement.html', {'form': form})

@login_required
@company_required
def edit_placement(request, placement_id):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    placement = get_object_or_404(Placement, id=placement_id, company=profile)
    
    if request.method == 'POST':
        form = PlacementForm(request.POST, instance=placement)
        if form.is_valid():
            form.save()
            messages.success(request, 'Placement updated successfully!')
            return redirect('companies:dashboard')
    else:
        form = PlacementForm(instance=placement)
    
    return render(request, 'companies/edit_placement.html', {'form': form, 'placement': placement})

@login_required
@company_required
def placement_applications(request, placement_id):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    placement = get_object_or_404(Placement, id=placement_id, company=profile)
    applications = Application.objects.filter(placement=placement).select_related('student__student_profile')
    
    # Group by status
    applied = applications.filter(status='applied')
    shortlisted = applications.filter(status='shortlisted')
    accepted = applications.filter(status='accepted')
    rejected = applications.filter(status='rejected')
    
    return render(request, 'companies/placement_applications.html', {
        'placement': placement,
        'applied': applied,
        'shortlisted': shortlisted,
        'accepted': accepted,
        'rejected': rejected,
    })

@login_required
@company_required
def shortlist_application(request, application_id):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    application = get_object_or_404(Application, id=application_id, placement__company=profile)
    
    if application.status == 'applied':
        application.status = 'shortlisted'
        application.save()
        messages.success(request, f'{application.student.username} has been shortlisted.')
    
    return redirect('companies:placement_applications', placement_id=application.placement.id)

@login_required
@company_required
def accept_application(request, application_id):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    application = get_object_or_404(Application, id=application_id, placement__company=profile)
    placement = application.placement
    
    # Check if quota is still available
    if placement.filled_count >= placement.quota:
        messages.error(request, 'Placement quota has been reached.')
        return redirect('companies:placement_applications', placement_id=placement.id)
    
    if application.status in ['applied', 'shortlisted']:
        application.status = 'accepted'
        application.save()
        
        # Increment filled count
        placement.filled_count += 1
        placement.save()
        
        messages.success(request, f'{application.student.username} has been accepted.')
    
    return redirect('companies:placement_applications', placement_id=application.placement.id)

@login_required
@company_required
def reject_application(request, application_id):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    application = get_object_or_404(Application, id=application_id, placement__company=profile)
    
    if application.status != 'rejected':
        application.status = 'rejected'
        application.save()
        messages.success(request, f'{application.student.username} has been rejected.')
    
    return redirect('companies:placement_applications', placement_id=application.placement.id)

def placement_detail(request, placement_id):
    placement = get_object_or_404(Placement, id=placement_id)
    has_applied = False
    
    if request.user.is_authenticated and request.user.is_student():
        has_applied = Application.objects.filter(student=request.user, placement=placement).exists()
    
    return render(request, 'companies/placement_detail.html', {
        'placement': placement,
        'has_applied': has_applied
    })

def company_detail(request, company_id):
    company = get_object_or_404(CompanyProfile, id=company_id)
    placements = Placement.objects.filter(company=company, is_active=True)
    
    return render(request, 'companies/company_detail.html', {
        'company': company,
        'placements': placements
    })