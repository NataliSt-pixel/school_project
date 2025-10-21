from django.shortcuts import render
from .models import Student, Teacher

def student_list(request):
    students = Student.objects.all().prefetch_related('teachers')
    return render(request, 'school/student_list.html', {'students': students})

def teacher_list(request):
    teachers = Teacher.objects.all().prefetch_related('students')
    return render(request, 'school/teacher_list.html', {'teachers': teachers})

def home(request):
    return render(request, 'school/home.html')