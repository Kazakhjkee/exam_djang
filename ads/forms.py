"""Forms for the bulletin board app."""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import Advertisement, Comment

User = get_user_model()

class AdvertisementForm(forms.ModelForm):
    """Form to create or edit an advertisement."""
    class Meta:
        model = Advertisement
        fields = ['title', 'body']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Заголовок'}),
            'body': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Текст объявления', 'rows': 6}),
        }


class CommentForm(forms.ModelForm):
    """Form to create a new comment."""
    class Meta:
        model = Comment
        fields = ['body']
        widgets = {
            'body': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Ваш комментарий', 'rows': 3}),
        }


class RegisterForm(UserCreationForm):
    """User registration form based on Django's UserCreationForm."""
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Имя пользователя'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Пароль'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Повторите пароль'}))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username',)
