



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Bill


# =========================
# PATIENT BILLING VIEW
# =========================
@login_required
def patient_billing(request):
    # 🔒 Only patient should access
    if request.user.profile.role != "patient":
        return render(request, "403.html")

    bills = Bill.objects.filter(
        appointment__patient=request.user
    ).select_related(
        "appointment",
        "appointment__doctor"
    )

    return render(
        request,
        "billing/patient_billing.html",
        {"bills": bills}
    )


# =========================
# ADMIN → MARK BILL AS PAID (STEP 6 🔥)
# =========================
@login_required
def mark_bill_paid(request, bill_id):
    # 🔒 Only admin
    if not request.user.is_superuser:
        messages.error(request, "Unauthorized access")
        return redirect("login")

    bill = get_object_or_404(Bill, id=bill_id)

    bill.status = "paid"
    bill.save()

    messages.success(request, "Bill marked as PAID")
    return redirect("custom_admin_dashboard")
