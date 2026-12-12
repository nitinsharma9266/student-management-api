from django.db import models

class Student(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=10)
    age=models.PositiveIntegerField()
    address=models.TextField()
    
    def __str__(self):
        return self.name