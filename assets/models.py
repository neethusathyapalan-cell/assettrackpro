from django.db import models
from django.contrib.auth.models import User

ASSET_STATUS = (
    ("available", "Available"),
    ("assigned", "Assigned"),
    ("maintenance", "Maintenance"),
)

REQUEST_STATUS = (
    ("open", "Open"),
    ("in_progress", "In Progress"),
    ("closed", "Closed"),
)

INVOICE_STATUS = (
    ("pending", "Pending"),
    ("approved", "Approved"),
    ("rejected", "Rejected"),
)


class Asset(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=200)
    serial_number = models.CharField(max_length=200, unique=True)
    purchase_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=ASSET_STATUS, default="available")
    assigned_to = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True, related_name="assets"
    )

    def __str__(self):
        return f"{self.name} ({self.serial_number})"


class ServiceRequest(models.Model):
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name="requests")
    raised_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=REQUEST_STATUS, default="open")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request #{self.id} - {self.asset} - {self.status}"


class Invoice(models.Model):
    service_request = models.ForeignKey(
        ServiceRequest, on_delete=models.CASCADE, related_name="invoices"
    )
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    file = models.FileField(upload_to="invoices/")
    status = models.CharField(max_length=20, choices=INVOICE_STATUS, default="pending")
    submitted_at = models.DateTimeField(auto_now_add=True)
    admin_remark = models.TextField(blank=True)

    def __str__(self):
        return f"Invoice #{self.id} - {self.amount} - {self.status}"