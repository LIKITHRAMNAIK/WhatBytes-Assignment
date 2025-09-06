from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'experience_years', 'phone', 'created_by', 'created_at')
    list_filter = ('specialization', 'experience_years', 'created_at', 'created_by')
    search_fields = ('name', 'phone', 'email', 'qualification')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
