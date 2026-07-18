from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from .models import Quiz
from .forms import QuizForm
from .models import Quiz, Result

def create_quiz(request):

    if request.method == "POST":

        form = QuizForm(
            request.POST,
            tutor=request.user
        )

        if form.is_valid():

            form.save()

            return redirect('quiz_list')

    else:

        form = QuizForm(
            tutor=request.user
        )

    return render(
        request,
        'create_quiz.html',
        {
            'form': form
        }
    )

def quiz_list(request):

    if request.user.role == 'tutor':

        quizzes = Quiz.objects.filter(
            course__tutor=request.user
        )

    else:

        quizzes = Quiz.objects.all()

    return render(
        request,
        'quiz_list.html',
        {
            'quizzes': quizzes
        }
    )


def quiz_detail(request, id):

    quiz = get_object_or_404(
        Quiz,
        id=id
    )

    return render(
        request,
        'quiz_detail.html',
        {
            'quiz': quiz
        }
    )


def edit_quiz(request, id):

    quiz = get_object_or_404(
        Quiz,
        id=id
    )

    if request.user != quiz.course.tutor:
        return redirect('quiz_list')

    if request.method == "POST":

        form = QuizForm(
            request.POST,
            instance=quiz,
            tutor=request.user
        )

        if form.is_valid():

            form.save()

            return redirect(
                'quiz_detail',
                id=quiz.id
            )

    else:

        form = QuizForm(
            instance=quiz,
            tutor=request.user
        )

    return render(
        request,
        'edit_quiz.html',
        {
            'form': form,
            'quiz': quiz
        }
    )


def delete_quiz(request, id):

    quiz = get_object_or_404(
        Quiz,
        id=id
    )

    if request.user != quiz.course.tutor:
        return redirect('quiz_list')

    if request.method == "POST":

        quiz.delete()

        return redirect('quiz_list')

    return render(
        request,
        'delete_quiz.html',
        {
            'quiz': quiz
        }
    )

def take_quiz(request, id):

    quiz = get_object_or_404(
        Quiz,
        id=id
    )

    if request.method == "POST":

        selected_answer = request.POST.get("answer")

        score = 0

        if selected_answer == quiz.correct_answer:
            score = 1

        Result.objects.create(
            student=request.user,
            quiz=quiz,
            score=score
        )

        return redirect('quiz_result')

    return render(
        request,
        'take_quiz.html',
        {
            'quiz': quiz
        }
    )
def quiz_result(request):

    results = Result.objects.filter(
        student=request.user
    )

    return render(
        request,
        'quiz_result.html',
        {
            'results': results
        }
    )