from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class User(AbstractUser):
    pass


class LightBulb(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    color = models.CharField(max_length=255)
    brightness = models.IntegerField()
    active = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Access(models.Model):
    user = models.ForeignKey("user.User", on_delete=models.CASCADE)
    Light = models.ForeignKey("user.LightBulb", on_delete=models.CASCADE)
