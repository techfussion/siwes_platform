from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.decorators import company_required
from .models import Review
from .forms import ReviewForm
from students.models import Application
from companies.models import CompanyProfile

@login_required
@company_required
def create_review(request, application_id):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    application = get_object_or_404(Application, id=application_id, placement__company=profile, status='accepted')
    
    # Check if review already exists
    if Review.objects.filter(company=profile, student=application.student, placement=application.placement).exists():
        messages.warning(request, 'You have already reviewed this student.')
        return redirect('companies:placement_applications', placement_id=application.placement.id)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.company = profile
            review.student = application.student
            review.placement = application.placement
            review.save()
            messages.success(request, 'Review submitted successfully!')
            return redirect('companies:placement_applications', placement_id=application.placement.id)
    else:
        form = ReviewForm()
    
    return render(request, 'reviews/create_review.html', {
        'form': form,
        'application': application
    })

@login_required
@company_required
def edit_review(request, review_id):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    review = get_object_or_404(Review, id=review_id, company=profile)
    
    if not review.is_editable():
        messages.error(request, 'Review can only be edited within 7 days of creation.')
        return redirect('companies:dashboard')
    
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            messages.success(request, 'Review updated successfully!')
            return redirect('companies:dashboard')
    else:
        form = ReviewForm(instance=review)
    
    return render(request, 'reviews/edit_review.html', {'form': form, 'review': review})

def student_reviews(request, student_id):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    student = get_object_or_404(User, id=student_id, role='student')
    reviews = Review.objects.filter(student=student).select_related('company', 'placement')
    
    # Calculate average rating
    avg_rating = 0
    if reviews.exists():
        total = sum(r.rating for r in reviews)
        avg_rating = total / reviews.count()
    
    return render(request, 'reviews/student_reviews.html', {
        'student': student,
        'reviews': reviews,
        'avg_rating': avg_rating
    })