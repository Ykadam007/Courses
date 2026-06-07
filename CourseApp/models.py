from django.db import models


# Create your models here.
class Course(models.Model):

    course_id =models.IntegerField()
    courseName = models.CharField(max_length=25)
    fees = models.FloatField()

