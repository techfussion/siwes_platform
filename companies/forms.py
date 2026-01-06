from django import forms
from .models import CompanyProfile, Placement

class CompanyProfileForm(forms.ModelForm):
    class Meta:
        model = CompanyProfile
        fields = [
            'company_name', 'company_logo', 'industry', 'size', 'description', 'location',
            'addresses', 'website', 'contact_email', 'contact_phone'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'addresses': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Enter each address on a new line'}),
        }

class PlacementForm(forms.ModelForm):
    class Meta:
        model = Placement
        fields = [
            'title', 'description', 'responsibilities', 'who_you_are', 'nice_to_have',
            'required_skills', 'department', 'required_level', 'duration', 'stipend', 
            'location', 'is_remote', 'deadline', 'quota'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'responsibilities': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Enter each responsibility on a new line'}),
            'who_you_are': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Enter each qualification on a new line'}),
            'nice_to_have': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Enter optional qualifications (one per line)'}),
            'required_skills': forms.Textarea(attrs={'rows': 3}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }