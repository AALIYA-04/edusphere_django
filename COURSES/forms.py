from django import forms


from COURSES.models import Course, Lesson
from .models import CourseAssignment, Submission


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = [
            'title',
            'description',

        ]


class LessonForm(forms.ModelForm):

    class Meta:

        model = Lesson

        fields = [
            'course',
            'title',
            'description',
            'video',
            'notes'
        ]


class AssignmentForm(forms.ModelForm):

    class Meta:
        model = CourseAssignment
        fields = [
            'course',
            'title',
            'description',
            'due_date'
        ]

    def __init__(self, *args, **kwargs):

        tutor = kwargs.pop('tutor', None)

        super().__init__(*args, **kwargs)

        if tutor:
            self.fields['course'].queryset = self.fields['course'].queryset.filter(
                tutor=tutor
            )


class SubmissionForm(forms.ModelForm):

    class Meta:
        model = Submission
        fields = [
            'assignment',
            'file'
        ]