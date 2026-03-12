from django import forms
from .models import LandlordIssue

class IssueForm(forms.ModelForm):
    class Meta:
        model = LandlordIssue
        fields = ['title', 'description', 'priority']
