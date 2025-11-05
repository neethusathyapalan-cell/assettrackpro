from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from assets.models import Asset, Invoice, ServiceRequest


@login_required
def index(request):
    return redirect("dashboard")


@login_required
def redirect_dashboard(request):
    role = request.user.employeeprofile.role

    if role == "ADMIN":
        return redirect("admin_dashboard")
    elif role == "MANAGER":
        return redirect("manager_dashboard")
    else:
        return redirect("employee_dashboard")


@login_required
def admin_dashboard(request):
    return render(request, "dashboards/admin_dashboard.html")


@login_required
def manager_dashboard(request):
    return render(request, "dashboards/manager_dashboard.html")


@login_required
def employee_dashboard(request):
    assets = Asset.objects.filter(assigned_to=request.user)
    requests = ServiceRequest.objects.filter(raised_by=request.user)
    invoices = Invoice.objects.filter(uploaded_by=request.user)

    return render(request, "dashboards/employee_dashboard.html", {
        "assets": assets,
        "requests": requests,
        "invoices": invoices,
    })