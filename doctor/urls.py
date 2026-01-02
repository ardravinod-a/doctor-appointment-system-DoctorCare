

from django.urls import path
from . import views

urlpatterns = [
    path('', views.doctor_dashboard, name='doctor_dashboard'),
    path('profile/', views.doctor_profile, name='doctor_profile'),
    path('profile/edit/', views.edit_doctor_profile, name='edit_doctor_profile'),
    path('appointments/', views.doctor_appointments, name='doctor_appointments'),
    path('availability/', views.set_availability, name='doctor_availability'),
]
