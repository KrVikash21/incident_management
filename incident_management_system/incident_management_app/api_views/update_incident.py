from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from incident_management_app.models import Incident
from incident_management_app.serializers import IncidentSerializer
import logging
logger = logging.getLogger(__name__)

@api_view(["PUT", "PATCH"])
def update_incident(request, incident_id):
    """
    Update an existing incident report.
    This API endpoint allows authenticated users to update details of an existing incident report   
    that they have created. Users can modify fields such as title, description, severity, and location.
    Args:
        request (Request): The HTTP request object containing updated incident details in the request data.
        incident_id (int): The ID of the incident to be updated.
    Returns:
        Response: A JSON response with the following possible outcomes:
            - Success (200): Updated incident details in JSON format.   
            - Incident not found (404): {"error": "Incident not found"}
    """
    try:
        incident_obj = Incident.objects.get(
            incident_id=incident_id,
            created_by=request.user
        )
        logger.info(f"Incident {incident_id} retrieved for update by user: {request.user.email}")
    except Incident.DoesNotExist:
        return Response(
            {"error": "Incident not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    incident_update = IncidentSerializer(
        incident_obj,
        data=request.data,
        partial=True
    )

    if incident_update.is_valid():
        incident_update.save()
        logger.info(f"Incident {incident_id} updated by user: {request.user.email}")
        return Response(incident_update.data)

    return Response(incident_update.errors, status=status.HTTP_400_BAD_REQUEST)
