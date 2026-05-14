from django import forms
from .models import Task


class detail_form(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name', 'time', 'decs']
