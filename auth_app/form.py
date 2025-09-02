from django import forms 
from django.contrib.auth.forms import UserCreationForm

class CustomUserCreationForm(UserCreationForm):
    password1= forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete':'new-passord'}),
        
    )
    password2=forms.CharField(
        label="Password confirmation",
        widget=forms.PasswordInput(attrs={'autocomplete' : 'new-password'}),
    )
      
    class Meta(UserCreationForm.Meta):
        fields =    UserCreationForm.Meta.fields + ("password1" , "password2")