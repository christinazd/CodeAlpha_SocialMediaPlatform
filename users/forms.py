from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    bio = forms.CharField(required=False, widget=forms.Textarea(attrs={'rows': 3}))

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'bio')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['bio'].label = 'Bio (optional)'


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('username', 'bio', 'profile_picture')
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3}),
        }
