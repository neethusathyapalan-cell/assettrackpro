from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("dashboard/", views.redirect_dashboard, name="dashboard"),  # ✅ correct
    path("admin/", views.admin_dashboard, name="admin_dashboard"),
    path("manager/", views.manager_dashboard, name="manager_dashboard"),
    path("employee/", views.employee_dashboard, name="employee_dashboard"),
]