from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class ServiceRequestModel(models.Model):

    CATEGORY_CHOICES = [
        ("IT","it"),
        ("HR","hr"),
        ("FINANCE","finanace"),
        ("ADMIN","admin"),
    ]
    PRIORITY_CHOICES =[
        ("LOW","low"),
        ("MEDIUM","medium"),
        ("HIGH","high"),
    ]

    STATUS_CHOICES= [
        ("OPEN","open"),
        ("IN_PROGRESS","in_progress"),
        ("RESOLVED","resolved"),
    ]

    user = models.ForeignKey(User,on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    description = models.TextField()
    category = models.CharField(max_length=30,choices=CATEGORY_CHOICES)
    priority = models.CharField(max_length=20,choices=PRIORITY_CHOICES)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES)
    created_at = models.DateField(auto_now_add=True)
