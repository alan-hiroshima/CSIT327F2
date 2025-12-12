from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length=20, primary_key=True)
    password = models.CharField(max_length=20)
    firstname = models.CharField(max_length=50)
    middlename = models.CharField(max_length=50, null=True)
    lastname = models.CharField(max_length=50)

    user_type = (('S', 'Student'), ('T', 'Teacher'))
    type =  models.CharField(max_length=1, choices=user_type)

    def __str__(self):
        return self.username + ' ' + self.middlename + ' ' + self.lastname

class Student(User):
    course = models.CharField(max_length=50)
    year = models.IntegerField(default=1)
    department = models.CharField(max_length=50)

    # def __str__(self):
    #     return self.username + ' ' + self.middlename + ' ' + self.lastname

class Teacher(User):
    age = models.IntegerField(default=1)

    # def __str__(self):
    #     return self.username + ' ' + self.middlename + ' ' + self.lastname

class Specialization(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='specializations')
    specialization = models.CharField(max_length=50)

    # def __str__(self):
    #     return f"{self.teacher} - {self.specialization}"
