from django import forms
from .models import ServiceRequest, Invoice, Asset


class ServiceRequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ["asset", "description"]


class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ["service_request", "amount", "file"]


class AssetAssignForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = ["assigned_to", "status"]
    
    
