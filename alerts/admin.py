from django.contrib import admin
from .models import Alert

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['incident', 'created_at']
    search_fields = ['message']
    readonly_fields = ['created_at']