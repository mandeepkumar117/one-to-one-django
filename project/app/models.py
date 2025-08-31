from django.db import models

# Create your models here.
class UserProfile(models.Model):
    adhar_no=models.IntegerField(unique=True)
    created_by=models.CharField(max_length=50)
    created_date=models.DateField()
class StudentData(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    contact=models.IntegerField(max_length=15)
    adhar_no=models.OneToOneField(UserProfile,on_delete=models.PROTECT)    


# class AdminPage(models.Model):
#     sno=models.AutoField(primary_key=True)