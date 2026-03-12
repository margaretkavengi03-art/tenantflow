from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from properties.models import Property, Unit

class LandlordRegistrationForm(UserCreationForm):
    phone_number = forms.CharField(max_length=15, required=True)
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone_number')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.LANDLORD
        if commit:
            user.save()
        return user

class TenantRegistrationForm(UserCreationForm):
    phone_number = forms.CharField(max_length=15, required=True)
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    
    # Tenants don't strictly *need* an immediate unit in MVP, but they can be assigned later.
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone_number')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.TENANT
        if commit:
            user.save()
        return user
