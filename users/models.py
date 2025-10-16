from django.db import models
from django.contrib.auth.models import AbstractUser

class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name

class User(AbstractUser):
    # username, email, password vienen de AbstractUser
    role = models.ForeignKey(Role, on_delete=models.PROTECT, null=True, blank=True, related_name='users')
    is_active = models.BooleanField(default=True)  # ya existe en AbstractUser, pero lo dejamos como alias lógico

    def __str__(self):
        return self.get_full_name() or self.username

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, related_name='student_profile')
    code = models.CharField(max_length=20, unique=True, help_text="Código interno del estudiante")
    career = models.CharField(max_length=100, blank=True, default='')
    def __str__(self):
        return f"{self.user.get_full_name()} ({self.code})"
