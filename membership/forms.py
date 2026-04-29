from django import forms
from .models import Member

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = [
            'account_number', 'tin', 'name', 'membership_type', 
            'date_of_birth', 'age', 'gender', 'occupation', 
            'subscription', 'cbu', 'initial_paid_up', 'savings', 'address'
        ]
        widgets = {
            'account_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Account Number'}),
            'tin': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'TIN'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'membership_type': forms.Select(attrs={'class': 'form-select'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'occupation': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Occupation'}),
            'subscription': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00'}),
            'cbu': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00'}),
            'initial_paid_up': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00'}),
            'savings': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Address', 'rows': 3}),
        }
