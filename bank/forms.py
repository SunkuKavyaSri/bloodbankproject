from django import forms
from django.contrib.auth.models import User
from .models import Donor

class DonorRegisterForm(forms.ModelForm):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField()

    class Meta:
        model = Donor
        fields = ['username', 'email', 'password', 'age', 'blood_group', 'phone', 'address']
