from django import forms
from .models import Anime


class Form(forms.ModelForm):
    class Meta:
        model = Anime
        fields = ['name', 'genre', 'main_c', 'ratings', 'img']
