from django.db import models

# Create your models here.
from django.db import models
from ACCOUNTS.models import User
from COURSES.models import Course


class Quiz(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    question = models.TextField()

    option1 = models.CharField(max_length=100)
    option2 = models.CharField(max_length=100)
    option3 = models.CharField(max_length=100)
    option4 = models.CharField(max_length=100)

    correct_answer = models.CharField(max_length=100)

    def __str__(self):
        return self.question


class Result(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE
    )

    score = models.IntegerField()

    def __str__(self):
        return str(self.score)