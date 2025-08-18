from django import forms 
from .models import Student

# class RegisterForm(forms.Form):
#     name=forms.CharField(max_length=50)
#     email=forms.EmailField()
#     contact=forms.IntegerField()
#     image= forms.ImageField()
#     resume=forms.FileField()

class RegisterForm(forms.ModelForm):
    class Meta:
        model= Student
        fields='__all__'

class Loginform(forms.ModelForm):
    class Meta:
        models=Student
        fiels=['email','contact']