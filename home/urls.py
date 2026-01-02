

from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("services/", views.services, name="services"),
    path("department/", views.department, name="department"),
    path("testimonials/", views.testimonials, name="testimonials"),

    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    
    path("custom_admin/", views.admin_dashboard, name="custom_admin_dashboard"),

    path("patient/dashboard/", views.patient_dashboard, name="patient_dashboard"),
    path("patient/profile/edit/", views.edit_patient_profile, name="edit_patient_profile"),

    path("doctor/dashboard/", views.doctor_dashboard, name="doctor_dashboard"),
    path("doctor/profile/", views.doctor_profile, name="doctor_profile"),
    path("doctor/profile/edit/", views.edit_doctor_profile, name="edit_doctor_profile"),
    path("doctor/appointments/", views.doctor_appointments, name="doctor_appointments"),
    


path(
    "admin/appointment/update/<int:appointment_id>/",
    views.admin_update_appointment_status,
    name="admin_update_appointment_status",
),

]
