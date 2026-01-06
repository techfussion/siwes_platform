from django.contrib import admin
from .models import StudentProfile, Application, Industry

@admin.register(Industry)
class IndustryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'institution', 'department', 'level', 'location']
    search_fields = ['user__username', 'institution', 'department']
    list_filter = ['level', 'institution']

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['student', 'placement', 'status', 'applied_at']
    list_filter = ['status', 'applied_at']
    search_fields = ['student__username', 'placement__title']