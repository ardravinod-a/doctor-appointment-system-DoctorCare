



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings

from home.models import Profile
from appointment.models import Appointment


# =========================
# HOME / STATIC PAGES
# =========================

def index(request):
    return render(request, "home/index.html")


def about(request):
    return render(request, "home/about.html")


def services(request):
    return render(request, "home/services.html")


def department(request):
    return render(request, "home/department.html")


def testimonials(request):
    return render(request, "home/testimonials.html")


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        message = request.POST.get("message")

        send_mail(
            subject="📩 New Contact Message – DoctorCare",
            message=f"""
New contact message received:

Name: {name}
Email: {email}
Phone: {phone}

Message:
{message}
""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_HOST_USER],
            fail_silently=False,
        )

        messages.success(request, "Your message has been sent successfully!")
        return redirect("contact")

    return render(request, "home/contact.html")


# =========================
# REGISTER
# =========================

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        role = request.POST.get("role")

        if not role:
            messages.error(request, "Please select a role")
            return redirect("register")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect("register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        profile = user.profile
        profile.role = role.lower()
        profile.save()

        messages.success(request, "Registration successful. Please login.")
        return redirect("login")

    return render(request, "home/register.html")


# =========================
# LOGIN
# =========================

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if not user:
            messages.error(request, "Invalid username or password")
            return redirect("login")

        auth_login(request, user)

        if user.is_superuser:
            return redirect("custom_admin_dashboard")

        if user.profile.role == "doctor":
            return redirect("doctor_dashboard")

        return redirect("patient_dashboard")

    return render(request, "home/login.html")


# =========================
# LOGOUT
# =========================

def logout_view(request):
    logout(request)
    return redirect("login")


# =========================
# DASHBOARDS
# =========================

@login_required
def patient_dashboard(request):
    if request.user.is_superuser:
        return redirect("custom_admin_dashboard")

    if request.user.profile.role != "patient":
        return redirect("doctor_dashboard")

    return render(request, "patient/patientdashboard.html")


@login_required
def doctor_dashboard(request):
    if request.user.is_superuser:
        return redirect("custom_admin_dashboard")

    if request.user.profile.role != "doctor":
        return redirect("patient_dashboard")

    return render(request, "doctor/doctordashboard.html")


# =========================
# DOCTOR PROFILE
# =========================

@login_required
def doctor_profile(request):
    if request.user.profile.role != "doctor":
        return redirect("patient_dashboard")

    return render(
        request,
        "doctor/doctorprofile.html",
        {"profile": request.user.profile}
    )


@login_required
def edit_doctor_profile(request):
    if request.user.profile.role != "doctor":
        return redirect("patient_dashboard")

    profile = request.user.profile

    if request.method == "POST":
        request.user.email = request.POST.get("email")
        request.user.save()

        profile.phone = request.POST.get("phone", "")
        profile.specialization = request.POST.get("specialization", "")

        exp = request.POST.get("experience")
        profile.experience = int(exp) if exp else None

        profile.save()
        messages.success(request, "Profile updated successfully")
        return redirect("doctor_profile")

    return render(
        request,
        "doctor/edit_doctor_profile.html",
        {"profile": profile}
    )


# =========================
# DOCTOR APPOINTMENTS
# =========================

@login_required
def doctor_appointments(request):
    if request.user.profile.role != "doctor":
        return redirect("patient_dashboard")

    appointments = Appointment.objects.filter(
        doctor=request.user
    ).order_by("date", "time")

    return render(
        request,
        "doctor/doctor_appointments.html",
        {"appointments": appointments}
    )


# =========================
# PATIENT PROFILE (✅ FIXED)
# =========================

@login_required
def edit_patient_profile(request):
    if request.user.profile.role != "patient":
        return redirect("doctor_dashboard")

    user = request.user
    profile = user.profile

    if request.method == "POST":
        # USER
        user.email = request.POST.get("email")
        user.save()

        # PROFILE
        profile.phone = request.POST.get("phone")
        age = request.POST.get("age")
        profile.age = int(age) if age else None
        profile.save()

        messages.success(request, "Profile updated successfully")
        return redirect("patient_dashboard")

    return render(
        request,
        "patient/edit_profile.html",
        {
            "user": user,
            "profile": profile,
        }
    )


# =========================
# CUSTOM ADMIN DASHBOARD
# =========================

@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect("login")

    doctors = Profile.objects.filter(role="doctor").select_related("user")
    appointments = Appointment.objects.select_related(
        "patient", "doctor"
    ).order_by("-date")

    return render(
        request,
        "custom_admin/dashboard.html",
        {
            "doctors": doctors,
            "appointments": appointments,
        }
    )


@login_required
def admin_update_appointment_status(request, appointment_id):
    if not request.user.is_superuser:
        return redirect("login")

    appointment = get_object_or_404(Appointment, id=appointment_id)

    if request.method == "POST":
        appointment.status = request.POST.get("status")
        appointment.save()
        messages.success(request, "Appointment status updated")

    return redirect("custom_admin_dashboard")
