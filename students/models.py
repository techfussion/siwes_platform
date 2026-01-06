from django.db import models
from django.conf import settings
from django.utils import timezone

class Industry(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    class Meta:
        verbose_name_plural = 'Industries'
    
    def __str__(self):
        return self.name

class StudentProfile(models.Model):
    LEVEL_CHOICES = [
        ('100', '100 Level'),
        ('200', '200 Level'),
        ('300', '300 Level'),
        ('400', '400 Level'),
        ('500', '500 Level'),
    ]
    
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    institution = models.CharField(max_length=200, blank=True)
    department = models.CharField(max_length=200, blank=True)
    level = models.CharField(max_length=3, choices=LEVEL_CHOICES, blank=True)
    cgpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    skills = models.TextField(blank=True, help_text='Comma-separated skills')
    bio = models.TextField(blank=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    portfolio_links = models.TextField(blank=True, help_text='One link per line')
    location = models.CharField(max_length=200, blank=True)
    preferred_industries = models.ManyToManyField(Industry, blank=True)
    preferred_locations = models.TextField(blank=True, help_text='Comma-separated locations')
    expected_duration = models.CharField(max_length=100, blank=True, help_text='e.g., 6 months')
    preferred_start_date = models.DateField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    def profile_completion_percentage(self):
        fields = [
            self.institution, self.department, self.level, self.cgpa,
            self.skills, self.bio, self.resume, self.portfolio_links,
            self.location, self.preferred_locations, self.expected_duration,
            self.preferred_start_date
        ]
        filled = sum(1 for field in fields if field)
        filled += 1 if self.preferred_industries.exists() else 0
        total = len(fields) + 1
        return int((filled / total) * 100)
    
    def get_skills_list(self):
        return [s.strip() for s in self.skills.split(',') if s.strip()]
    
    def get_portfolio_links_list(self):
        return [link.strip() for link in self.portfolio_links.split('\n') if link.strip()]

class Application(models.Model):
    STATUS_CHOICES = [
        ('applied', 'Applied'),
        ('shortlisted', 'Shortlisted'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]
    
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications')
    placement = models.ForeignKey('companies.Placement', on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    cover_letter = models.TextField(blank=True)
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['student', 'placement']
        ordering = ['-applied_at']
    
    def __str__(self):
        return f"{self.student.username} - {self.placement.title} ({self.get_status_display()})"