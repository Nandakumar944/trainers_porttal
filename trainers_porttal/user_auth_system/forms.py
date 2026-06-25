from django import forms
from django.contrib.auth.models import User


class LoginForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Enter Username'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter Password'})
    )


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        label='Enter Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter Password'})
    )

    confirm_password = forms.CharField(
        label='Reenter Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'})
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Enter your Username ......'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your Email .......'}),
        }

    def clean_email(self):
        email = self.cleaned_data['email']
        if email and not email.endswith('@dcl.in'):
            raise forms.ValidationError('Email should not end with @dcl.in')
        
        return email
    
    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Username already exists. Please choose a different one.')
        
        return username
    
    def clean(self):
        cleaned_data = super().clean()
        pwd = cleaned_data['password']
        pwd2 = cleaned_data['confirm_password']

        if pwd != pwd2:
            raise forms.ValidationError('Password and Confirm Password do not match.')
        
        return cleaned_data
    
