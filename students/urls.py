from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('profile/', views.profile_view, name='profile'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('browse/', views.browse_placements, name='browse_placements'),
    path('apply/<int:placement_id>/', views.apply_placement, name='apply_placement'),
    path('recommendations/', views.recommendations_view, name='recommendations'),
]