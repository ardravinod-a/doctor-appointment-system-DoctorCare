from django.db import models
from appointment.models import Appointment


class Bill(models.Model):
    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE,
        related_name="bill"
    )

    amount = models.PositiveIntegerField(default=500)

    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("paid", "Paid"),
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Bill - {self.appointment.patient.username}"
