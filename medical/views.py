





from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import MedicalRecord
from appointment.models import Appointment


# =========================
# MEDICAL RECORDS (DOCTOR & PATIENT)
# =========================
@login_required
def medical_records(request):
    profile = request.user.profile

    if profile.role == "doctor":
        records = MedicalRecord.objects.filter(
            doctor=request.user
        ).select_related("patient", "appointment")

    elif profile.role == "patient":
        records = MedicalRecord.objects.filter(
            patient=request.user
        ).select_related("doctor", "appointment")

    else:
        records = MedicalRecord.objects.none()

    return render(
        request,
        "medical/medical_records.html",
        {"records": records}
    )


# =========================
# EDIT MEDICAL RECORD (DOCTOR ONLY)
# =========================
@login_required
def edit_medical_record(request, appointment_id):
    # 🔒 Only doctors allowed
    if request.user.profile.role != "doctor":
        messages.error(request, "Unauthorized access")
        return redirect("medical_records")

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        doctor=request.user   # 🔥 doctor can edit only their appointments
    )

    record, created = MedicalRecord.objects.get_or_create(
        appointment=appointment,
        defaults={
            "patient": appointment.patient,
            "doctor": request.user
        }
    )

    if request.method == "POST":
        record.diagnosis = request.POST.get("diagnosis", "")
        record.prescription = request.POST.get("prescription", "")
        record.notes = request.POST.get("notes", "")
        record.save()

        messages.success(request, "Medical record saved successfully")
        return redirect("medical_records")

    return render(
        request,
        "medical/edit_medical_record.html",
        {"record": record, "appointment": appointment}
    )


# =========================
# PATIENT MEDICAL RECORDS (OPTIONAL SEPARATE PAGE)
# =========================
@login_required
def patient_medical_records(request):
    if request.user.profile.role != "patient":
        messages.error(request, "Unauthorized access")
        return redirect("medical_records")

    records = MedicalRecord.objects.filter(
        patient=request.user
    ).select_related("doctor", "appointment")

    return render(
        request,
        "patient/patient_medical_records.html",
        {"records": records}
    )
