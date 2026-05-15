from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User


class RegForm(UserCreationForm):
    mail = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'mail', 'password1', 'password2']
