from django import forms
from .models import Quiz


class QuizForm(forms.ModelForm):

    class Meta:

        model = Quiz

        fields = [
            'course',
            'question',
            'option1',
            'option2',
            'option3',
            'option4',
            'correct_answer'
        ]

    def __init__(self, *args, **kwargs):

        tutor = kwargs.pop('tutor', None)

        super().__init__(*args, **kwargs)

        if tutor:

            self.fields['course'].queryset = self.fields['course'].queryset.filter(
                tutor=tutor
            )