from django.db import models

# Create your models here.

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.IntegerField()

    course = models.ForeignKey("Course", on_delete=models.CASCADE, related_name="students")

    def __str__(self) -> str:
        return f'{self.last_name.title()}, {self.first_name.title()} {self.middle_name[0].upper()}. | {self.course}'


class Course(models.Model):
    name = models.CharField(max_length=50)
    type = models.ForeignKey("CourseType", on_delete=models.CASCADE, related_name="courses")

    def __str__(self) -> str:
        return f'{self.type} - {self.name}'


class CourseType(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self) -> str:
        return self.name