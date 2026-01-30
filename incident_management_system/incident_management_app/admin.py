from django.contrib import admin

# Register your models here.
from .models import Incident




class IncidentAdmin(admin.ModelAdmin):
    list_display = ("incident_id", "incident_details", "priority", "status", "created_by", "reported_at")
    search_fields = ("incident_id", "incident_details", "created_by__username")
    list_filter = ("priority", "status", "reported_at")
    ordering = ("-reported_at",)
admin.site.register(Incident, IncidentAdmin)