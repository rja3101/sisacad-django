# SISACAD (Django)

Migración del esqueleto de "Sistema Académico" a **Django** con apps separadas:
- `users`: usuarios y roles (User personalizado + Profile Student)
- `courses`: cursos y grupos (Course, CourseGroup)
- `scheduling`: aulas y franjas horarias (Classroom, ScheduleBlock)
- `academics`: matrícula, sesiones, registros y asistencia (Enrollment, Session, Record, Attendance)

## Arranque rápido

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py seed_roles
python manage.py createsuperuser  # crea admin

python manage.py runserver
```

Entra a `/admin` para gestionar datos.

## Notas de diseño
- `User` extiende `AbstractUser` y añade FK a `Role` y relación 1:1 opcional con `Student`.
- Reglas de **no solape** en horarios se validan en `ScheduleBlock.clean()` y se asegura `start < end` con `CheckConstraint`.
- Matrícula evita duplicados con `UniqueConstraint` (`student`, `course_group`).
- Nombres de tablas y campos en inglés para evitar problemas con caracteres especiales.
