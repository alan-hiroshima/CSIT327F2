import datetime

from django.db import models
from account.models import Teacher, Student


# Create your models here.
class Room(models.Model):
    roomID = models.AutoField(primary_key=True)
    roomName = models.CharField(max_length=50, default="No room")

    # def __str__(self):
    #     return self.roomName + ' ' + self.roomID

class Event(models.Model):
    eventID = models.AutoField(primary_key=True)
    eventTitle = models.CharField(max_length=100)
    dateofevent = models.DateField(default=datetime.date.today)
    maxparticipants = models.IntegerField(default=0)

    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    # teacher = models.ManyToManyField(Teacher)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, null=True)
    student = models.ManyToManyField(Student, through = "AttendEvent", related_name="attend")


    def __str__(self):
        return self.eventTitle + ", Date of Event: " + str(self.dateofevent)

class AttendEvent(models.Model):
    username = models.ForeignKey(Student, on_delete=models.CASCADE)
    eventID = models.ForeignKey(Event, on_delete=models.CASCADE)
    status =  models.BooleanField(default=False)
    dateRegistered = models.DateField(default=datetime.date.today)

    # def __str__(self):
    #     return f"{self.username.username} - {self.eventID.eventTitle}"

