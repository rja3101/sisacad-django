from django.db import models
from users.models import Student
from courses.models import CourseGroup

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course_group = models.ForeignKey(CourseGroup, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateField(auto_now_add=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['student','course_group'], name='uniq_enrollment')
        ]
    def __str__(self):
        return f"{self.student} -> {self.course_group}"

class Session(models.Model):
    course_group = models.ForeignKey(CourseGroup, on_delete=models.CASCADE, related_name='sessions')
    date = models.DateField()
    duration_minutes = models.PositiveIntegerField(default=90)
    status = models.CharField(max_length=20, default='programada')
    def __str__(self):
        return f"Sesión {self.course_group} {self.date}"
    class Meta:
        unique_together = ('course_group','date')

class Record(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='records')
    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='records')
    # Campos de evaluación (ejemplo simple)
    score = models.FloatField(null=True, blank=True)
    remarks = models.CharField(max_length=255, blank=True, default='')
    class Meta:
        unique_together = ('student','session')
    def __str__(self):
        return f"Record {self.student} - {self.session}"

class Attendance(models.Model):
    record = models.OneToOneField(Record, on_delete=models.CASCADE, related_name='attendance')
    present = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Asistencia {self.record} = {'Presente' if self.present else 'Ausente'}"
