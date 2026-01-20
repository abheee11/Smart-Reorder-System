from django import forms
from django.contrib.auth.models import User
from .models import Product

class SignUpForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}))
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'link', 'frequency_days', 'last_ordered_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Egg Carton, Shampoo, etc.'}),
            'link': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://amazon.in/...'}),
            'frequency_days': forms.Select(attrs={'class': 'form-select'}),
            'last_ordered_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
