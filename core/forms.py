from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile, Post, Guess
from django.contrib.auth.forms import AuthenticationForm

class UserLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'

            if field_name == 'username':
                field.help_text = ''

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['age', 'place']
        widgets = {
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'place': forms.TextInput(attrs={'class': 'form-control'}),
        }

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['image', 'actual_location']
        labels = {
            'image': 'Upload a photo of the place',
            'actual_location': 'Where is this? (The secret answer)',
        }
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'actual_location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Eiffel Tower'}),
        }

class GuessForm(forms.ModelForm):
    class Meta:
        model = Guess
        fields = ['guess_text']
        labels = {
            'guess_text': '', 
        }
        widgets = {
            'guess_text': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Type your guess here...',
            }),
        }