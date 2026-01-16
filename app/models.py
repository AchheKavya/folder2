from django.db import models

# Create your models here.

class User(models.Model):
    username=models.CharField()
    email=models.EmailField(unique=True)
    password=models.CharField()
    profile_image=models.ImageField()
    is_active=models.BooleanField()
    is_staff=models.BooleanField()
    created_at=models.DateTimeField()

class Otp(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    otp=models.IntegerField()
    created_at=models.DateTimeField()
    is_verified=models.BooleanField()