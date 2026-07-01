from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'email', 'roll_no', 'course']
    list_filter = ['course']
    search_fields = ['first_name', 'last_name', 'email', 'roll_no']
    ordering = ['id']