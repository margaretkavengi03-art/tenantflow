from django import forms
from .models import Property, Unit, TenantProfile

class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = ['property_name', 'location', 'number_of_units', 'description']

class UnitForm(forms.ModelForm):
    class Meta:
        model = Unit
        fields = ['property', 'unit_number', 'rent_amount', 'is_occupied']

    def __init__(self, landlord, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['property'].queryset = Property.objects.filter(landlord=landlord)

class TenantAssignForm(forms.ModelForm):
    class Meta:
        model = TenantProfile
        fields = ['assigned_unit', 'move_in_date']

    def __init__(self, landlord, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['assigned_unit'].queryset = Unit.objects.filter(property__landlord=landlord)
        self.fields['move_in_date'].widget = forms.DateInput(attrs={'type': 'date'})
