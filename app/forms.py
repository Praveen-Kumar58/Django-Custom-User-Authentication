from django import forms
from app.models import *
class CustomUserMF(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model=CustomUser
        
        fields=['fname','lname','password','email','profile_photo']
        