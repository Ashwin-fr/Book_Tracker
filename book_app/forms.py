from django import forms
from django.contrib.auth.forms import UserCreationForm
from book_app.models import User,Book,UserProfile

class SignUpForm(UserCreationForm):

    class Meta:

        model = User

        fields = ['username','email','password1','password2','phone']


class OtpVerificationForm(forms.Form):

    otp = forms.CharField(label='OTP')


class LoginForm(forms.Form):

    username = forms.CharField()

    password = forms.CharField(widget=forms.PasswordInput)


class BookForm(forms.ModelForm):

    class Meta:

        model = Book

        exclude = ('owner','created_at')

class ProfileCreateForm(forms.ModelForm):

    class Meta:

        model = UserProfile

        exclude = ('owner',)