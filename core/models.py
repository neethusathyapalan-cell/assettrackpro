from django.db import models
from django.contrib.auth.models import User

ROLE_CHOICES = (
    ("admin", "Admin"),
    ("employee", "Employee"),
    ("manager", "Project Manager"),
)


class EmployeeProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="employee")
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"
