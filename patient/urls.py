from django.urls import path
from . import views

urlpatterns = [
    path('', views.patient_dashboard, name='patient_dashboard'),
    path('profile/', views.patient_profile, name='patient_profile'),
    path('profile/edit/', views.edit_patient_profile, name='edit_patient_profile'),
    path('appointments/', views.patient_appointments, name='patient_appointments'),
    path('appointment-status/', views.appointment_status, name='appointment_status'),
    path('doctorlist/', views.patient_doctorlist, name='patient_doctorlist'),
    path('medical-records/', views.patient_medical_records, name='patient_medical_records'),
    path('billing/', views.patient_billing, name='patient_billing'),
    path('reviews/', views.patient_reviews, name='patient_reviews'),
    

]
