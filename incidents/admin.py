from django.contrib import admin
from .models import Incident

@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):
    list_display = ['title', 'incident_type', 'status', 'created_by', 'created_at']
    list_filter = ['incident_type', 'status']
    search_fields = ['title', 'description']
    readonly_fields = ['created_at']