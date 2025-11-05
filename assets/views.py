from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Asset, ServiceRequest, Invoice
from .forms import ServiceRequestForm, InvoiceForm, AssetAssignForm
from django.db.models import Q
from django.contrib import messages


@login_required
def asset_list(request):
    user = request.user
    if user.employeeprofile.role == "admin" or user.employeeprofile.role == "manager":
        assets = Asset.objects.all()
    else:
        assets = Asset.objects.filter(assigned_to=user)
        return render(request, "assets/asset_list.html", {"assets": assets})


@login_required
def asset_search(request):
    q = request.GET.get("q", "")
    status = request.GET.get("status", "")
    assets = Asset.objects.all()
    if q:
        assets = assets.filter(
            Q(name__icontains=q)
            | Q(category__icontains=q)
            | Q(serial_number__icontains=q)
        )
    if status:
        assets = assets.filter(status=status)
        return render(
            request,
            "assets/asset_list.html",
            {"assets": assets, "q": q, "status": status},
        )


@login_required
def asset_detail(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    if request.method == "POST" and request.user.employeeprofile.role == "admin":
        form = AssetAssignForm(request.POST, instance=asset)
    if form.is_valid():
        form.save()
        messages.success(request, "Asset updated")
        return redirect("asset_detail", pk=asset.pk)
    else:
        form = AssetAssignForm(instance=asset)
        return render(
            request, "assets/asset_detail.html", {"asset": asset, "form": form}
        )


@login_required
def create_service_request(request):
    if request.method == "POST":
        form = ServiceRequestForm(request.POST)
    if form.is_valid():
        sr = form.save(commit=False)
        sr.raised_by = request.user
        sr.save()
        messages.success(request, "Service request created")
        return redirect("asset_list")
    else:
        form = ServiceRequestForm()
        return render(request, "assets/service_request_form.html", {"form": form})


@login_required
def invoice_list(request):
    user = request.user
    if user.employeeprofile.role == "admin":
        invoices = Invoice.objects.all()
    else:
        invoices = Invoice.objects.filter(uploaded_by=user)
        return render(request, "assets/invoices.html", {"invoices": invoices})


@login_required
def process_invoice(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)

    if request.method == "POST" and request.user.employeeprofile.role == "admin":
        action = request.POST.get("action")
        remark = request.POST.get("admin_remark", "")
    if action == "approve":
        invoice.status = "approved"
    elif action == "reject":
        invoice.status = "rejected"
        invoice.admin_remark = remark
        invoice.save()
        messages.success(request, "Invoice processed")
        return redirect("invoice_list")
    return render(request, "assets/invoice_detail.html", {"invoice": invoice})
