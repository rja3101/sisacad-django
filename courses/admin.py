from django.contrib import admin
from .models import Course, CourseGroup

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id','name')
    search_fields = ('name',)

@admin.register(CourseGroup)
class CourseGroupAdmin(admin.ModelAdmin):
    list_display = ('id','course','code','teacher')
    search_fields = ('course__name','code','teacher__username','teacher__first_name','teacher__last_name')
    list_filter = ('course',)
