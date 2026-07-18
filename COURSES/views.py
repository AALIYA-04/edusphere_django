from django.shortcuts import render, get_object_or_404

# Create your views here.
from django.shortcuts import render,redirect
from .models import ( Course,Lesson, Enrollment,CourseAssignment,Submission
)
from .forms import (CourseForm,LessonForm,AssignmentForm,SubmissionForm
)
from django.shortcuts import get_object_or_404

def create_course(request):

    form = CourseForm()

    if request.method == 'POST':

        form = CourseForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            course = form.save(commit=False)

            course.tutor = request.user

            course.save()

            return redirect(
                'course_list'
            )

    return render(
        request,
        'create_course.html',
        {'form':form}
    )


def course_list(request):

    if request.user.role == 'tutor':

        courses = Course.objects.filter(
            tutor=request.user
        )

    else:

        courses = Course.objects.all()

    return render(
        request,
        'course_list.html',
        {
            'courses': courses
        }
    )


def course_detail(request, id):

    course = get_object_or_404(
        Course,
        id=id
    )

    enrolled = False

    if request.user.role == 'student':
        enrolled = Enrollment.objects.filter(
            student=request.user,
            course=course
        ).exists()

    return render(
        request,
        'course_detail.html',
        {
            'course': course,
            'enrolled': enrolled
        }
    )


def edit_course(request, id):

    course = get_object_or_404(Course, id=id)

    # Allow only the tutor who created the course
    if request.user != course.tutor:
        return redirect('course_list')

    if request.method == 'POST':

        form = CourseForm(
            request.POST,
            request.FILES,
            instance=course
        )

        if form.is_valid():
            form.save()
            return redirect('course_detail', id=course.id)

    else:
        form = CourseForm(instance=course)

    return render(
        request,
        'edit_course.html',
        {
            'form': form,
            'course': course
        }
    )

def delete_course(request, id):

    course = get_object_or_404(
        Course,
        id=id
    )

    if request.user != course.tutor:
        return redirect('course_list')

    if request.method == "POST":

        course.delete()

        return redirect('course_list')

    return render(
        request,
        'delete_course.html',
        {
            'course': course
        }
    )





def create_lesson(request):

    form = LessonForm()

    if request.method == 'POST':

        form = LessonForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect('lesson_list')

    return render(
        request,
        'create_lesson.html',
        {
            'form': form
        }
    )


def lesson_list(request):

    lessons = Lesson.objects.all()

    return render(
        request,
        'lesson_list.html',
        {
            'lessons': lessons
        }
    )


def lesson_detail(request, id):

    lesson = Lesson.objects.get(id=id)

    return render(
        request,
        'lesson_detail.html',
        {
            'lesson': lesson
        }
    )

def edit_lesson(request, id):

    lesson = get_object_or_404(
        Lesson,
        id=id
    )

    if request.method == "POST":

        form = LessonForm(
            request.POST,
            request.FILES,
            instance=lesson
        )

        if form.is_valid():

            form.save()

            return redirect(
                'lesson_detail',
                id=lesson.id
            )

    else:

        form = LessonForm(
            instance=lesson
        )

    return render(
        request,
        'edit_lesson.html',
        {
            'form': form,
            'lesson': lesson
        }
    )

def delete_lesson(request, id):

    lesson = get_object_or_404(
        Lesson,
        id=id
    )

    if request.method == "POST":

        lesson.delete()

        return redirect(
            'lesson_list'
        )

    return render(
        request,
        'delete_lesson.html',
        {
            'lesson': lesson
        }
    )


def enroll_course(request, id):

    course = get_object_or_404(
        Course,
        id=id
    )

    Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    return redirect('my_courses')

def my_courses(request):

    enrollments = Enrollment.objects.filter(
        student=request.user
    )

    return render(
        request,
        'my_courses.html',
        {
            'enrollments': enrollments
        }
    )

def create_assignment(request):

    if request.method == "POST":

        form = AssignmentForm(
            request.POST,
            tutor=request.user
        )

        if form.is_valid():

            form.save()
            print("Assignment saved")

            return redirect('assignment_list')

        else:

            print(form.errors)

    else:

        form = AssignmentForm(
            tutor=request.user
        )

    return render(
        request,
        'create_assignment.html',
        {
            'form': form
        }
    )
def assignment_list(request):

    assignments = CourseAssignment.objects.all()

    return render(
        request,
        'assignment_list.html',
        {
            'assignments': assignments
        }
    )
def assignment_detail(request, id):

    assignment = get_object_or_404(
        CourseAssignment,
        id=id
    )

    return render(
        request,
        'assignment_detail.html',
        {
            'assignment': assignment
        }
    )
def edit_assignment(request, id):

    assignment = get_object_or_404(
        CourseAssignment,
        id=id
    )

    if request.method == "POST":

        form = AssignmentForm(
            request.POST,
            instance=assignment,
            tutor=request.user
        )

        if form.is_valid():

            form.save()

            return redirect(
                'assignment_detail',
                id=assignment.id
            )

    else:

        form = AssignmentForm(
            instance=assignment,
            tutor=request.user
        )

    return render(
        request,
        'edit_assignment.html',
        {
            'form': form,
            'assignment': assignment
        }
    )
def delete_assignment(request, id):

    assignment = get_object_or_404(
        CourseAssignment,
        id=id
    )

    if request.method == "POST":

        assignment.delete()

        return redirect(
            'assignment_list'
        )

    return render(
        request,
        'delete_assignment.html',
        {
            'assignment': assignment
        }
    )
