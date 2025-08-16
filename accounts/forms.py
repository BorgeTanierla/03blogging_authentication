from django import forms
from django.contrib.auth.models import User
from .models import CustomCreationForm


class CreationForm(CustomCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'border border-black rounded-2xl p-2'
