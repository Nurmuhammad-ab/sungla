from django.db import models

# Create your models here.
class Sungla(models.Model):
    name = models.CharField(max_length=200)
    img= models.ImageField(upload_to='Sungla/')
    def __str__(self):
        return self.name
class Shop(models.Model):
    name = models.CharField(max_length=200)
    img= models.ImageField(upload_to='Sungla/')
    text= models.TextField()
    def __str__(self):
        return self.name
class Glasses(models.Model):
    name = models.CharField(max_length=200)
    img1= models.ImageField(upload_to='Glasses/')
    img2= models.ImageField(upload_to='Glasses/')
    img3= models.ImageField(upload_to='Glasses/')
    img4= models.ImageField(upload_to='Glasses/')
    img5= models.ImageField(upload_to='Glasses/')
    img6= models.ImageField(upload_to='Glasses/')
    img7= models.ImageField(upload_to='Glasses/')
    img8= models.ImageField(upload_to='Glasses/')
    text= models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.name
class Best(models.Model):
    name = models.CharField(max_length=200)
    img= models.ImageField(upload_to='Best/')
    text= models.TextField()
    def __str__(self):
        return self.name
class Client(models.Model):
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    text= models.TextField()
    img= models.ImageField(upload_to='Client/')
    def __str__(self):
        return self.name
class Contact(models.Model):
    name1=models.CharField(max_length=200)
    name2=models.CharField(max_length=200)
    phone = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    message= models.TextField()
    def __str__(self):
        return self.name1

