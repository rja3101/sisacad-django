from django.db import models
from django.core.exceptions import ValidationError
from django.conf import settings
from courses.models import CourseGroup

DAYS = [(i, d) for i, d in enumerate(['Lunes','Martes','Miércoles','Jueves','Viernes','Sábado','Domingo'], start=1)]

class Classroom(models.Model):
    name = models.CharField(max_length=50, unique=True)
    kind = models.CharField(max_length=30, default='Aula')
    capacity = models.PositiveIntegerField(default=30)
    def __str__(self):
        return self.name

class ScheduleBlock(models.Model):
    day = models.IntegerField(choices=DAYS)
    start_time = models.TimeField()
    end_time = models.TimeField()
    classroom = models.ForeignKey(Classroom, on_delete=models.PROTECT, related_name='blocks')
    group = models.ForeignKey(CourseGroup, on_delete=models.CASCADE, related_name='blocks')
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='blocks')

    def clean(self):
        # start < end
        if self.start_time >= self.end_time:
            raise ValidationError("La hora de inicio debe ser menor que la hora de fin.")
        # No solape por aula
        qs = ScheduleBlock.objects.filter(classroom=self.classroom, day=self.day)
        if self.pk:
            qs = qs.exclude(pk=self.pk)
        overlap = qs.filter(start_time__lt=self.end_time, end_time__gt=self.start_time).exists()
        if overlap:
            raise ValidationError("Solape de horario en el mismo aula.")
        # No solape por docente
        qs2 = ScheduleBlock.objects.filter(teacher=self.teacher, day=self.day)
        if self.pk:
            qs2 = qs2.exclude(pk=self.pk)
        overlap2 = qs2.filter(start_time__lt=self.end_time, end_time__gt=self.start_time).exists()
        if overlap2:
            raise ValidationError("El docente ya tiene un bloque en esa franja.")
        # No solape por grupo
        qs3 = ScheduleBlock.objects.filter(group=self.group, day=self.day)
        if self.pk:
            qs3 = qs3.exclude(pk=self.pk)
        overlap3 = qs3.filter(start_time__lt=self.end_time, end_time__gt=self.start_time).exists()
        if overlap3:
            raise ValidationError("El grupo ya tiene un bloque en esa franja.")

    def __str__(self):
        return f"{self.get_day_display()} {self.start_time}-{self.end_time} ({self.classroom})"

    class Meta:
        constraints = [
            models.CheckConstraint(check=models.Q(start_time__lt=models.F('end_time')), name='start_before_end'),
        ]
