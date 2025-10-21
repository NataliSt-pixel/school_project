from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя учителя')
    subject = models.CharField(max_length=50, verbose_name='Предмет')

    class Meta:
        verbose_name = 'Учитель'
        verbose_name_plural = 'Учителя'

    def __str__(self):
        return f"{self.name} ({self.subject})"

    def get_students_count(self):
        return self.students.count()


class Student(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя ученика')
    teachers = models.ManyToManyField(
        Teacher,
        related_name='students',
        verbose_name='Учителя',
        blank=True
    )

    class Meta:
        verbose_name = 'Ученик'
        verbose_name_plural = 'Ученики'

    def __str__(self):
        return self.name

    def get_teachers_list(self):
        return ", ".join([str(teacher) for teacher in self.teachers.all()])