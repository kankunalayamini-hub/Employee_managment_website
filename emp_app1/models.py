from django.db import models


# Create your models here.
        
class Employee(models.Model):
    ename = models.CharField(max_length=100)
    emp_id = models.IntegerField()
    designation = models.CharField()
    date = models.DateField()
    package=models.IntegerField()
    experience = models.IntegerField()


class Latest_news(models.Model):
    details=models.CharField()


class Calender(models.Model):
    date=models.DateField()
    occasion=models.CharField()