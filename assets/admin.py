from django.contrib import admin
from .models import Asset, ServiceRequest, Invoice


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "serial_number", "status", "assigned_to")
    list_filter = ("status", "category")
    search_fields = ("name", "serial_number")


@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ("id", "asset", "raised_by", "status", "created_at")
    list_filter = ("status",)


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "service_request",
        "uploaded_by",
        "amount",
        "status",
        "submitted_at",
    )
    list_filter = ("status",)
