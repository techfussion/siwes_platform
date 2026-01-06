from django import forms
from .models import StudentProfile, Application

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = [
            'institution', 'department', 'level', 'cgpa', 'skills', 'bio',
            'resume', 'portfolio_links', 'location', 'preferred_industries',
            'preferred_locations', 'expected_duration', 'preferred_start_date'
        ]
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
            'skills': forms.Textarea(attrs={'rows': 3}),
            'portfolio_links': forms.Textarea(attrs={'rows': 3}),
            'preferred_locations': forms.Textarea(attrs={'rows': 2}),
            'preferred_start_date': forms.DateInput(attrs={'type': 'date'}),
            'preferred_industries': forms.CheckboxSelectMultiple(),
        }

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['cover_letter']
        widgets = {
            'cover_letter': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Optional: Tell the company why you are interested...'})
        }