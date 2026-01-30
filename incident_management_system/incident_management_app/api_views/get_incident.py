from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from incident_management_app.models import Incident
from incident_management_app.serializers import IncidentSerializer
import logging
logger = logging.getLogger(__name__)


@api_view(["GET"])
def get_incident(request, incident_id):
    """
    Retrieve details of a specific incident report by its ID.
    This API endpoint allows authenticated users to fetch the details of an incident report
    they have created by providing the incident ID in the URL.
    Args:
        request (Request): The HTTP request object. 
        incident_id (str): The unique identifier of the incident to be retrieved.
    Returns:
        Response: A JSON response with the following possible outcomes:
            - Success (200): Incident details in JSON format.
            - Incident not found (404): {"error": "Incident not found"}
    """
    try:
        incident = Incident.objects.get(
            incident_id=incident_id,
            created_by=request.user
        )
        logger.info(f"Incident {incident_id} retrieved by user: {request.user.email}")
    except Incident.DoesNotExist:
        return Response(
            {"error": f"Incident not found{incident_id} and {request.user.email}"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = IncidentSerializer(incident)
    return Response(serializer.data)
