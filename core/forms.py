from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'club_name', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your@email.com',
            }),
            'club_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your club or organization name',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Tell us about your club and what you need...',
            }),
        }
        labels = {
            'name': 'Your Name',
            'email': 'Email Address',
            'club_name': 'Club Name',
            'message': 'Tell us about your club and what you need',
        }
