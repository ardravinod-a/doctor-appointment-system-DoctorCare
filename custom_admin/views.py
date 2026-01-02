
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .decorators import admin_required
from appointment.models import Appointment
from home.models import Profile


# =========================
# ADMIN DASHBOARD
# =========================
@login_required
@admin_required
def admin_dashboard(request):
    doctors = Profile.objects.filter(role='doctor')
    patients = Profile.objects.filter(role='patient')
    appointments = Appointment.objects.all()

    return render(
        request,
        'custom_admin/dashboard.html',
        {
            'doctors': doctors,
            'patients': patients,
            'appointments': appointments,
        }
    )


# =========================
# CHANGE APPOINTMENT STATUS
# =========================
@login_required
@admin_required
def change_appointment_status(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    if request.method == 'POST':
        appointment.status = request.POST.get('status')
        appointment.save()

    return redirect('admin_dashboard')


# =========================
# DELETE DOCTOR
# =========================
@login_required
@admin_required
def delete_doctor(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('admin_dashboard')
