from django.db import models
from django.conf import settings
from django.utils import timezone

class CompanyProfile(models.Model):
    SIZE_CHOICES = [
        ('1-10', '1-10 employees'),
        ('11-50', '11-50 employees'),
        ('51-200', '51-200 employees'),
        ('201-500', '201-500 employees'),
        ('500+', '500+ employees'),
    ]
    
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='company_profile')
    company_name = models.CharField(max_length=200)
    company_logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    industry = models.ForeignKey('students.Industry', on_delete=models.SET_NULL, null=True, blank=True)
    size = models.CharField(max_length=20, choices=SIZE_CHOICES, blank=True)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=200, blank=True, help_text='Primary location')
    addresses = models.TextField(blank=True, help_text='Full addresses for all locations (one per line)')
    website = models.URLField(blank=True)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    
    def __str__(self):
        return self.company_name
    
    def get_addresses_list(self):
        return [addr.strip() for addr in self.addresses.split('\n') if addr.strip()]

class Placement(models.Model):
    company = models.ForeignKey(CompanyProfile, on_delete=models.CASCADE, related_name='placements')
    title = models.CharField(max_length=200)
    description = models.TextField()
    responsibilities = models.TextField(help_text='One responsibility per line')
    who_you_are = models.TextField(help_text='Required qualifications/characteristics (one per line)')
    nice_to_have = models.TextField(blank=True, help_text='Optional qualifications (one per line)')
    required_skills = models.TextField(help_text='Comma-separated skills')
    department = models.CharField(max_length=100)
    required_level = models.CharField(max_length=100, help_text='e.g., 300 Level and above')
    duration = models.CharField(max_length=100, help_text='e.g., 6 months')
    stipend = models.CharField(max_length=100, blank=True, help_text='e.g., NGN 50,000/month or Unpaid')
    location = models.CharField(max_length=200)
    is_remote = models.BooleanField(default=False)
    deadline = models.DateField()
    quota = models.PositiveIntegerField(default=1, help_text='Total number of interns needed')
    filled_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} at {self.company.company_name}"
    
    def is_quota_filled(self):
        return self.filled_count >= self.quota
    
    def slots_remaining(self):
        return max(0, self.quota - self.filled_count)
    
    def get_required_skills_list(self):
        return [s.strip() for s in self.required_skills.split(',') if s.strip()]
    
    def get_responsibilities_list(self):
        return [r.strip() for r in self.responsibilities.split('\n') if r.strip()]
    
    def get_who_you_are_list(self):
        return [w.strip() for w in self.who_you_are.split('\n') if w.strip()]
    
    def get_nice_to_have_list(self):
        return [n.strip() for n in self.nice_to_have.split('\n') if n.strip()]
    
    def is_expired(self):
        return timezone.now().date() > self.deadline
    
    def save(self, *args, **kwargs):
        # Auto-deactivate if quota filled
        if self.is_quota_filled():
            self.is_active = False
        super().save(*args, **kwargs)