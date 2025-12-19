from django.db import models
class Project(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    image=models.ImageField(upload_to='projects/')
    def __str__(self): return self.name
class Client(models.Model):
    name=models.CharField(max_length=100)
    designation=models.CharField(max_length=100)
    description=models.TextField()
    image=models.ImageField(upload_to='clients/')
    def __str__(self): return self.name
class Contact(models.Model):
    full_name=models.CharField(max_length=100)
    email=models.EmailField()
    mobile=models.CharField(max_length=15)
    city=models.CharField(max_length=50)
class Newsletter(models.Model):
    email=models.EmailField(unique=True)
from image_cropping import ImageRatioField

class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')
    cropping = ImageRatioField('image', '450x350')

class Client(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='clients/')
    cropping = ImageRatioField('image', '450x350')