from django.contrib import admin
from .models import Course, Lesson, Enrollment
from .models import CourseAssignment, Submission

admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Enrollment)
admin.site.register(CourseAssignment)
admin.site.register(Submission)