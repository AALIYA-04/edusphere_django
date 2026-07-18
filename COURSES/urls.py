from django.urls import path
from . import views

urlpatterns = [

    path(
        'create/',
        views.create_course,
        name='create_course'
    ),

    path(
        '',
        views.course_list,
        name='course_list'
    ),

    path(
        'detail/<int:id>/',
        views.course_detail,
        name='course_detail'
    ),

    path(
        'edit/<int:id>/',
        views.edit_course,
        name='edit_course'
    ),
    path(
        'delete/<int:id>/',
        views.delete_course,
        name='delete_course'
    ),




path(
    'lesson/create/',
    views.create_lesson,
    name='create_lesson'
),

path(
    'lesson/',
    views.lesson_list,
    name='lesson_list'
),

path(
    'lesson/<int:id>/',
    views.lesson_detail,
    name='lesson_detail'
),

path(
    'lesson/edit/<int:id>/',
    views.edit_lesson,
    name='edit_lesson'
),

path(
    'lesson/delete/<int:id>/',
    views.delete_lesson,
    name='delete_lesson'
),

path(
    'enroll/<int:id>/',
    views.enroll_course,
    name='enroll_course'
),

path(
    'my-courses/',
    views.my_courses,
    name='my_courses'
),

path(
    'assignments/create/',
    views.create_assignment,
    name='create_assignment'
),

path(
    'assignments/',
    views.assignment_list,
    name='assignment_list'
),

path(
    'assignments/<int:id>/',
    views.assignment_detail,
    name='assignment_detail'
),

path(
    'assignments/edit/<int:id>/',
    views.edit_assignment,
    name='edit_assignment'
),

path(
    'assignments/delete/<int:id>/',
    views.delete_assignment,
    name='delete_assignment'
),
]





