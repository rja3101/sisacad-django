from django.contrib import admin
from .models import Enrollment, Session, Record, Attendance

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('id','student','course_group','enrolled_at')
    list_filter = ('course_group',)
    search_fields = ('student__user__username','student__user__first_name','student__user__last_name','course_group__course__name','course_group__code')

@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('id','course_group','date','duration_minutes','status')
    list_filter = ('course_group','status')
    search_fields = ('course_group__course__name','course_group__code')

@admin.register(Record)
class RecordAdmin(admin.ModelAdmin):
    list_display = ('id','student','session','score')
    list_filter = ('session__course_group',)
    search_fields = ('student__user__username','session__course_group__course__name')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('id','record','present','timestamp')
    list_filter = ('present',)
