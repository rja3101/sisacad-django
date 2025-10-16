from django.contrib import admin
from .models import Role, User, Student
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    search_fields = ['name']
    list_display = ['id','name']

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = DjangoUserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )
    list_display = ('username','email','first_name','last_name','role','is_active','is_staff')
    list_filter = ('role','is_staff','is_superuser','is_active')
    search_fields = ('username','email','first_name','last_name')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('user','code','career')
    search_fields = ('user__username','user__first_name','user__last_name','code')
