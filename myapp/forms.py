from django.shortcuts import render,redirect 
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django import forms
from .models import User,Product,Category,UserInfo

class CustomUserForm(UserCreationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control my-3','placeholder':'Username'}))
    email =forms.EmailField(widget=forms.TextInput(attrs={'class':'form-control my-3','placeholder':'Email'}))
    password1 =forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control my-3','placeholder':'Enter Password'}))
    password2 =forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control my-2','placeholder':'Confirm Password'}))
    class Meta:
        model = User
        fields = ['username','email','password1','password2']

class ProductForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label='-- Select Category --',
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Product
        fields = [
            'category',
            'slug',
            'name',
            'image',
            'small_description',
            'description',
            'price',
            'trending',
        ]
        widgets = {
            'slug': forms.TextInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'small_description': forms.Textarea(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'trending': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class UserInfoForm(forms.ModelForm):
    class Meta:
        model = UserInfo
        fields = [
            'first_name',
            'last_name',
            'phone_no',
            'location',
            'shop_name'
        ]
        widgets = {
            'first_name':forms.TextInput(attrs={'class':'form-control'}),
            'last_name':forms.TextInput(attrs={'class':'form-control'}),
            'phone_no':forms.NumberInput(attrs={'class':'form-control'}),
            'location':forms.TextInput(attrs={'class':'form-control'}),
            'shop_name':forms.TextInput(attrs={'class':'form-control'})
        }