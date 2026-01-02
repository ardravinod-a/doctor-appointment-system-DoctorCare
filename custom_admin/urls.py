



from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path(
        'appointment/<int:appointment_id>/status/',
        views.change_appointment_status,
        name='admin_change_appointment_status'
    ),

    path(
        'doctor/delete/<int:user_id>/',
        views.delete_doctor,
        name='admin_delete_doctor'
    ),
]
