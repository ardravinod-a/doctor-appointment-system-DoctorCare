from django.db import models
from django.conf import settings
from appointment.models import Appointment

User = settings.AUTH_USER_MODEL


class MedicalRecord(models.Model):
    # One medical record per appointment
    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE,
        related_name="medical_record"
    )

    # Who the record belongs to
    patient = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="medical_records_as_patient"
    )

    # Who created/edited the record
    doctor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="medical_records_as_doctor"
    )

    diagnosis = models.TextField(blank=True)
    prescription = models.TextField(blank=True)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Record: {self.patient} → {self.doctor}"
