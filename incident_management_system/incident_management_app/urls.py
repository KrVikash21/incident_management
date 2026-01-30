from django.urls import path
from incident_management_app.api_views import (
    list_incidents,
    create_incident,
    get_incident,
    update_incident,
    search_incident,
    print_incident,
)

urlpatterns = [
    path("incidents", list_incidents),
    path("incidents/create", create_incident),
    path("incidents/search", search_incident), #buggy line
    path("incidents/<str:incident_id>", get_incident),
    path("incidents/<str:incident_id>/update", update_incident),
    path("incidents/<str:incident_id>/print/", print_incident),
    
]
