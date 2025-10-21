from django.contrib import admin
from .models import Teacher, Student


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'get_students_count')
    search_fields = ('name', 'subject')
    list_filter = ('subject',)

    def get_students_count(self, obj):
        return obj.students.count()

    get_students_count.short_description = 'Количество студентов'


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'get_teachers_list')
    search_fields = ('name',)
    filter_horizontal = ('teachers',)

    def get_teachers_list(self, obj):
        return ", ".join([teacher.name for teacher in obj.teachers.all()])

    get_teachers_list.short_description = 'Учителя'
