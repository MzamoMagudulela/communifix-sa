from django import forms
from .models import Issue

class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ['title', 'issue_type', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
