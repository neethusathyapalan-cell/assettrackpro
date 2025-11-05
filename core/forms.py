from django import forms
from django.contrib.auth.models import User
from .models import EmployeeProfile


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]


class ProfileForm(forms.ModelForm):
    class Meta:
        model = EmployeeProfile
        fields = ["role", "phone", "department"]
