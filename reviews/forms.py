from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'performance_comment', 'technical_skills_comment', 'soft_skills_comment']
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 0, 'max': 100, 'placeholder': 'Enter rating (0-100)'}),
            'performance_comment': forms.Textarea(attrs={'rows': 3}),
            'technical_skills_comment': forms.Textarea(attrs={'rows': 3}),
            'soft_skills_comment': forms.Textarea(attrs={'rows': 3}),
        }
    
    def clean_rating(self):
        rating = self.cleaned_data['rating']
        if rating < 0 or rating > 100:
            raise forms.ValidationError('Rating must be between 0 and 100.')
        return rating