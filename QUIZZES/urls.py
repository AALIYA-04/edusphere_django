from django.urls import path
from . import views

urlpatterns = [

    path(
        'create/',
        views.create_quiz,
        name='create_quiz'
    ),

    path(
        '',
        views.quiz_list,
        name='quiz_list'
    ),

    path(
        '<int:id>/',
        views.quiz_detail,
        name='quiz_detail'
    ),

    path(
        'edit/<int:id>/',
        views.edit_quiz,
        name='edit_quiz'
    ),

    path(
        'delete/<int:id>/',
        views.delete_quiz,
        name='delete_quiz'
    ),

    path(
        'take/<int:id>/',
        views.take_quiz,
        name='take_quiz'
    ),

    path(
        'results/',
        views.quiz_result,
        name='quiz_result'
    ),

]