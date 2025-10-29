from django.db import models
import uuid

class Student(models.Model):
    id = models.UUIDField(default = uuid.uuid4, primary_key= True)
    username = models.CharField(max_length = 128)
    email = models.EmailField(max_length=128, unique=True)
    password = models.CharField(max_length = 128)


    class Meta:
        db_table = "students"




# Create your models here.
