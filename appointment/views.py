from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings

from appointment.models import Appointment
from doctor.models import DoctorAvailability
from billing.models import Bill   # ✅ BILLING IMPORT


# ==================================================
# BOOK APPOINTMENT (PATIENT)
# ==================================================
@login_required
def book_appointment(request):
    if request.user.profile.role != "patient":
        messages.error(request, "Only patients can book appointments")
        return redirect("login")

    doctors = User.objects.filter(profile__role="doctor")
    availabilities = DoctorAvailability.objects.select_related("doctor")

    if request.method == "POST":
        doctor_id = request.POST.get("doctor")
        date = request.POST.get("date")
        time = request.POST.get("time")
        reason = request.POST.get("reason")

        if not (doctor_id and date and time):
            messages.error(request, "All fields are required")
            return redirect("book_appointment")

        doctor = get_object_or_404(User, id=doctor_id, profile__role="doctor")

        if Appointment.objects.filter(
            patient=request.user,
            doctor=doctor,
            date=date,
            time=time
        ).exists():
            messages.error(request, "You already booked this slot")
            return redirect("book_appointment")

        appointment = Appointment.objects.create(
            patient=request.user,
            doctor=doctor,
            date=date,
            time=time,
            reason=reason,
            status="pending"
        )

        # 📧 EMAIL TO ADMIN
        send_mail(
            subject="📅 New Appointment Request – DoctorCare",
            message=f"""
A new appointment has been booked.

Patient: {appointment.patient.username}
Doctor: Dr. {appointment.doctor.username}
Date: {appointment.date}
Time: {appointment.time}
Reason: {appointment.reason}
""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_HOST_USER],
            fail_silently=False,
        )

        messages.success(request, "Appointment booked successfully!")
        return redirect("patient_appointments")

    return render(
        request,
        "appointment/book_appointment.html",
        {
            "doctors": doctors,
            "availabilities": availabilities
        }
    )


# ==================================================
# ADMIN APPROVES APPOINTMENT
# ==================================================
@login_required
def admin_approve_appointment(request, appointment_id):
    if not request.user.is_superuser:
        messages.error(request, "Unauthorized access")
        return redirect("login")

    appointment = get_object_or_404(Appointment, id=appointment_id)
    appointment.status = "approved"
    appointment.save()

    # 📧 EMAIL TO PATIENT
    send_mail(
        subject="✅ Appointment Approved – DoctorCare",
        message=f"""
Dear {appointment.patient.username},

Your appointment has been APPROVED.

Doctor: Dr. {appointment.doctor.username}
Date: {appointment.date}
Time: {appointment.time}

Please arrive on time.
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[appointment.patient.email],
        fail_silently=False,
    )

    messages.success(request, "Appointment approved")
    return redirect("custom_admin_dashboard")


# ==================================================
# DOCTOR FINISHES APPOINTMENT
# ==================================================
@login_required
def doctor_finish_appointment(request, appointment_id):
    if request.user.profile.role != "doctor":
        messages.error(request, "Unauthorized access")
        return redirect("login")

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        doctor=request.user
    )

    if appointment.status != "approved":
        messages.error(request, "Appointment is not approved yet")
        return redirect("doctor_dashboard")

    appointment.status = "finished"
    appointment.save()

    # 📧 EMAIL TO ADMIN
    send_mail(
        subject="🩺 Appointment Finished – DoctorCare",
        message=f"""
Doctor has completed the appointment.

Patient: {appointment.patient.username}
Doctor: Dr. {appointment.doctor.username}
Date: {appointment.date}
Time: {appointment.time}

Please complete billing.
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.EMAIL_HOST_USER],
        fail_silently=False,
    )

    messages.success(request, "Appointment marked as finished")
    return redirect("doctor_dashboard")


# ==================================================
# ADMIN COMPLETES APPOINTMENT & GENERATES BILL
# ==================================================
@login_required
def complete_appointment(request, appointment_id):
    if not request.user.is_superuser:
        messages.error(request, "Only admin can complete appointments")
        return redirect("login")

    appointment = get_object_or_404(Appointment, id=appointment_id)

    if appointment.status != "finished":
        messages.error(request, "Doctor has not finished this appointment yet")
        return redirect("custom_admin_dashboard")

    appointment.status = "completed"
    appointment.save()

    # ✅ CREATE BILL ONLY ONCE
    Bill.objects.get_or_create(
        appointment=appointment,
        defaults={"amount": 500}
    )

    messages.success(request, "Appointment completed & bill generated")
    return redirect("custom_admin_dashboard")
