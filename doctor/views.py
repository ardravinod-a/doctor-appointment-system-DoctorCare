



from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from appointment.models import Appointment
from doctor.models import DoctorAvailability


# ===================== DASHBOARD =====================
@login_required
def doctor_dashboard(request):
    return render(request, 'doctor/doctordashboard.html')


# ===================== PROFILE VIEW =====================
@login_required
def doctor_profile(request):
    profile = request.user.profile   # SINGLE SOURCE

    return render(
        request,
        'doctor/doctorprofile.html',
        {'profile': profile}
    )


# ===================== EDIT PROFILE =====================
@login_required
def edit_doctor_profile(request):
    profile = request.user.profile   # SAME OBJECT

    if request.method == "POST":

        # User table
        request.user.email = request.POST.get("email")
        request.user.save()

        # Profile table
        profile.specialization = request.POST.get("specialization") or ""
        profile.phone = request.POST.get("phone") or ""

        exp = request.POST.get("experience")
        profile.experience = int(exp) if exp else None

        profile.save()

        messages.success(request, "Profile updated successfully")
        return redirect("doctor_profile")

    return render(
        request,
        "doctor/edit_doctor_profile.html",
        {'profile': profile}
    )


# ===================== APPOINTMENTS =====================
@login_required
def doctor_appointments(request):
    appointments = Appointment.objects.filter(
        doctor_id=request.user.id
    ).order_by('-created_at')

    return render(
        request,
        'doctor/doctorappointments.html',
        {'appointments': appointments}
    )


# ===================== AVAILABILITY =====================
@login_required
def set_availability(request):
    if request.method == "POST":
        DoctorAvailability.objects.create(
            doctor_id=request.user.id,
            day=request.POST.get('day'),
            start_time=request.POST.get('start_time'),
            end_time=request.POST.get('end_time')
        )
        return redirect('doctor_availability')

    availabilities = DoctorAvailability.objects.filter(
        doctor_id=request.user.id
    )

    return render(
        request,
        'doctor/set_availability.html',
        {'availabilities': availabilities}
    )
