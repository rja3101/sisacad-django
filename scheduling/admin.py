from django.contrib import admin
from .models import Classroom, ScheduleBlock

@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('id','name','kind','capacity')
    search_fields = ('name','kind')

@admin.register(ScheduleBlock)
class ScheduleBlockAdmin(admin.ModelAdmin):
    list_display = ('id','day','start_time','end_time','classroom','group','teacher')
    list_filter = ('day','classroom')
    search_fields = ('classroom__name','group__course__name','group__code','teacher__username','teacher__first_name','teacher__last_name')
