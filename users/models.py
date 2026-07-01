from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Espejo de User.kt:
    data class User(id, name, username, email, password, profileImageUrl)

    'username', 'email' y 'password' ya vienen de AbstractUser.
    Se agregan 'name' y 'profile_image_url' para completar el match.
    """
    name = models.CharField(max_length=150, blank=True, default="")
    profile_image_url = models.URLField(blank=True, default="")

    def __str__(self):
        return self.username
