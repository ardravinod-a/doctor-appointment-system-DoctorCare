

from django.urls import path
from appointment import views

urlpatterns = [
    # patient booking
    path(
        "book/",
        views.book_appointment,
        name="book_appointment"
    ),

    
    path(
        "admin/appointment/approve/<int:appointment_id>/",
        views.admin_approve_appointment,
        name="admin_approve_appointment"
    ),
    path(
    "admin/appointment/complete/<int:appointment_id>/",
    views.complete_appointment,
    name="complete_appointment"
),
path(
    "doctor/appointment/finish/<int:appointment_id>/",
    views.doctor_finish_appointment,
    name="doctor_finish_appointment"
),

]
