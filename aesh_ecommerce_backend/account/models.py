from unittest.util import _MAX_LENGTH
from django.contrib.auth.models import AbstractUser
from django.db import models
# This Abstract User Means :- It Help To Modify Predifined User-
class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('seller', 'Seller'),
        ('customer', 'Customer'),
    )
    Gender_Choice = [
        ("male","Male"),
        ("women","Women"),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    mobile_no = models.CharField(max_length=20,blank=True,null=True)
    email=models.CharField(max_length=50,unique=True)
    gender = models.CharField(max_length=20,choices=Gender_Choice, null=True, blank=True)
