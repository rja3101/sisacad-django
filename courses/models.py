from django.db import models
from django.conf import settings

class Course(models.Model):
    name = models.CharField(max_length=150, unique=True)
    syllabus = models.TextField(blank=True, default='')
    def __str__(self):
        return self.name

class CourseGroup(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='groups')
    code = models.CharField(max_length=20, help_text="Código del grupo, p. ej. A-2025B")
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='teaching_groups')
    def __str__(self):
        return f"{self.course.name} - {self.code}"
    class Meta:
        unique_together = ('course','code')
