from django.contrib import admin
from .models import CompanyProfile, Placement

@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'industry', 'size', 'location']
    search_fields = ['company_name', 'location']
    list_filter = ['industry', 'size']

@admin.register(Placement)
class PlacementAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'location', 'quota', 'filled_count', 'is_active', 'deadline']
    list_filter = ['is_active', 'is_remote', 'created_at']
    search_fields = ['title', 'company__company_name']