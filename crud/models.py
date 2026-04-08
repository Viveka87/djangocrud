from django.db import models

# Create your models here.
class Register(models.Model):
    name=models.CharField(max_length=50)
    class Gender(models.TextChoices):
      Male='M','Male'
      Female='F','Female'
      Others='O','Others'
    gender=models.CharField(max_length=1,choices=Gender.choices)
    dob=models.DateField()
    email=models.EmailField(max_length=100)
    phone_number=models.CharField(max_length=15)
    city_choices=[
       ('Chennai','Chennai'),
       ('Bangalore','Bangalore'),
       ('Madurai','Madurai'),
       ('Coimbatore','Coimbatore'),
       ('Trichy','Trichy'),
       ('Salem','Salem'),
       ('Tanjore','Tanjore'),
       ('Trunelveli','Trunelveli'),
       ('Erode','Erode'),
       ('Dindigul','Dindigul'),
    ]
    city=models.CharField(max_length=20,choices=city_choices)
    resume = models.FileField(upload_to='resumes/')
    photo = models.ImageField(upload_to='photos/')
    description=models.TextField(max_length=300)

    def __str__(self):
        return self.name
