from django.db import models

# Create your models here.


class student(models.Model):
    Name = models.CharField(max_length=50)
    Email=models.EmailField()
    Contact=models.IntegerField()
    Image=models.ImageField(upload_to='image/')
    Document=models.FileField(upload_to='file/')
    Password=models.CharField(max_length=50)

class Query(models.Model):
    Email=models.EmailField()
    Query=models.CharField(max_length=50)