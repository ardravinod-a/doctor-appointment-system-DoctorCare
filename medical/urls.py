

from django.urls import path
from . import views

urlpatterns = [
    path(
        "",
        views.medical_records,
        name="medical_records"
    ),

    path(
        "record/<int:appointment_id>/",
        views.edit_medical_record,
        name="edit_medical_record"   # 🔥 FIXED NAME
    ),

    path(
        "patient/",
        views.patient_medical_records,
        name="patient_medical_records"
    ),


     path(
        "patient/records/",
        views.patient_medical_records,
        name="patient_medical_records"
    ),
]
