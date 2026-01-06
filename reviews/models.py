from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

class Review(models.Model):
    company = models.ForeignKey('companies.CompanyProfile', on_delete=models.CASCADE, related_name='reviews_given')
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews_received')
    placement = models.ForeignKey('companies.Placement', on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveIntegerField(help_text='Rating from 0-100')
    performance_comment = models.TextField(blank=True)
    technical_skills_comment = models.TextField(blank=True)
    soft_skills_comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['company', 'student', 'placement']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Review for {self.student.username} by {self.company.company_name}"
    
    def is_editable(self):
        # Can edit within 7 days
        time_diff = timezone.now() - self.created_at
        return time_diff <= timedelta(days=7)