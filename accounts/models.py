from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class CustomCreationForm(UserCreationForm):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user
