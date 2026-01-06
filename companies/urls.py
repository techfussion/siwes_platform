from django.urls import path
from . import views

app_name = 'companies'

urlpatterns = [
    path('profile/', views.profile_view, name='profile'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('placements/create/', views.create_placement, name='create_placement'),
    path('placements/<int:placement_id>/edit/', views.edit_placement, name='edit_placement'),
    path('placements/<int:placement_id>/applications/', views.placement_applications, name='placement_applications'),
    path('applications/<int:application_id>/shortlist/', views.shortlist_application, name='shortlist_application'),
    path('applications/<int:application_id>/accept/', views.accept_application, name='accept_application'),
    path('applications/<int:application_id>/reject/', views.reject_application, name='reject_application'),
    path('placements/<int:placement_id>/', views.placement_detail, name='placement_detail'),
    path('<int:company_id>/', views.company_detail, name='company_detail'),
]