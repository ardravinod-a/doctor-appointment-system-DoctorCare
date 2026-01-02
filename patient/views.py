from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from appointment.models import Appointment
from home.models import Profile


# =========================
# PATIENT DASHBOARD
# =========================

@login_required
def patient_dashboard(request):
    return render(request, 'patient/patientdashboard.html')


# =========================
# PATIENT PROFILE
# =========================

@login_required
def patient_profile(request):
    return render(request, 'patient/patientprofile.html')


@login_required
def edit_patient_profile(request):
    profile = Profile.objects.filter(user=request.user).first()

    if not profile:
        messages.error(request, "Profile not found")
        return redirect("patient_dashboard")

    if request.method == "POST":
        request.user.email = request.POST.get("email")
        request.user.save()

        profile.age = request.POST.get("age") or None
        profile.phone = request.POST.get("phone")
        profile.save()

        messages.success(request, "Profile updated successfully")
        return redirect("patient_profile")

    return render(
        request,
        "patient/edit_profile.html",
        {"profile": profile}
    )


# =========================
# PATIENT APPOINTMENTS
# =========================

@login_required
def patient_appointments(request):
    return render(request, 'patient/patientappointments.html')


@login_required
def appointment_status(request):
    appointments = Appointment.objects.filter(
        patient=request.user
    ).order_by('-created_at')

    return render(
        request,
        'patient/appointment_status.html',
        {'appointments': appointments}
    )


# =========================
# MEDICAL RECORDS
# =========================

@login_required
def patient_medical_records(request):
    return render(request, 'patient/patientmedicalrecords.html')


# =========================
# BILLING & REVIEWS
# =========================

@login_required
def patient_billing(request):
    return render(request, 'patient/patientbilling.html')


@login_required
def patient_reviews(request):
    return render(request, 'patient/patientreviews.html')


# =========================
# DOCTORS LIST (DYNAMIC)
# =========================

@login_required
def patient_doctorlist(request):
    doctors = Profile.objects.filter(role='doctor')

    return render(
        request,
        'patient/patientdoctorlist.html',
        {'doctors': doctors}
    )
