from django.db import models

# Create your models here.
class Login(models.Model):
    id=models.IntegerField(primary_key=True,auto_created=True)
    username=models.CharField(max_length=225)
    password=models.CharField(max_length=16)
    status=models.CharField(max_length=20)
class Session(models.Model):
    id=models.IntegerField(primary_key=True,auto_created=True)
    session_name=models.CharField(max_length=20)
    create_at=models.TimeField()
class tbl_course(models.Model):
    id=models.IntegerField(primary_key=True,auto_created=True)
    session_name=models.CharField(max_length=20)
    course_name=models.CharField(max_length=200)
    duration=models.CharField(max_length=100)
    course_fees=models.IntegerField(max_length=10)
    create_at=models.TimeField()