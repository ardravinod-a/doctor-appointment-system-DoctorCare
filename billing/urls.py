


from django.urls import path
from . import views

urlpatterns = [
    # Patient billing page
    path("patient/", views.patient_billing, name="patient_billing"),

    
    path(
        "admin/mark-paid/<int:bill_id>/",
        views.mark_bill_paid,
        name="mark_bill_paid"
    ),
]
