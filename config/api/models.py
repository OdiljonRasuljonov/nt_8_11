from django.db import models
from django.contrib.auth.models import User


class ConstructionCompany(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    phone = models.CharField(max_length=20)
    logo = models.ImageField(upload_to='logo/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Building(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    address = models.CharField(max_length=100)
    company = models.ForeignKey(
        ConstructionCompany,
        on_delete=models.CASCADE,
        related_name='buildings'
    )

    def __str__(self):
        return self.name


class Comment(models.Model):
    message = models.CharField(max_length=200)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    building = models.ForeignKey(Building, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.message}"