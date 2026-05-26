from django.db import models

# Create your models here.
class user(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField()
    password=models.CharField(max_length=10)

    def __str__(self):
        return self.name
    
class doctors(models.Model):
    name=models.CharField()  
    specialization=models.CharField() 
    phone=models.IntegerField()
    email=models.EmailField()
    address=models.CharField()
    availabledateandtime=models.CharField()
    biography=models.CharField()
    education=models.CharField()
    image=models.ImageField(upload_to="doctors/")
    def __str__(self):
     return self.name

