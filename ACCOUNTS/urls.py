from django.urls import path
from . import views
from .views import student_dashboard, tutor_dashboard

urlpatterns=[
#account
    path('register/',views.register,name='register'),
    path('login/',views.login_view,name='login'),
    path('student-dashboard/',student_dashboard,name='student_dashboard'),
    path('tutor-dashboard/',tutor_dashboard,name='tutor_dashboard'),
    path( 'logout/',views.user_logout,name='logout'),
    path(
        'profile/',
        views.profile,
        name='profile'
    ),

    path(
        'profile/edit/',
        views.edit_profile,
        name='edit_profile'
    ),
]