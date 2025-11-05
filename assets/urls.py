from django.urls import path
from . import views

urlpatterns = [
    path("", views.asset_list, name="asset_list"),
    path("search/", views.asset_search, name="asset_search"),
    path("<int:pk>/", views.asset_detail, name="asset_detail"),
    path(
        "service/request/new/",
        views.create_service_request,
        name="create_service_request",
    ),
    path("invoices/", views.invoice_list, name="invoice_list"),
    path("invoice/<int:pk>/process/", views.process_invoice, name="process_invoice"),
]
