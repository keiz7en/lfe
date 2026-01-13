from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('form/', views.questionnaire_form, name='questionnaire_form'),
    path('success/<int:pk>/', views.success, name='success'),
    path('download/<int:pk>/', views.download_pdf, name='download_pdf'),
    path('submissions/', views.view_submissions, name='view_submissions'),
]
