from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('create/<int:application_id>/', views.create_review, name='create_review'),
    path('edit/<int:review_id>/', views.edit_review, name='edit_review'),
    path('student/<int:student_id>/', views.student_reviews, name='student_reviews'),
]