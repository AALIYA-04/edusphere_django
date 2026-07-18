from django.db import models

# Create your models here.
from django.db import models
from ACCOUNTS.models import User
from COURSES.models import Course


class Assignment(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    file = models.FileField(
        upload_to='assignments/'
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.student} - {self.course}"