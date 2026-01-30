from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from incident_management_app.models import Incident
from incident_management_app.serializers import IncidentSerializer, IncidentSearchSerializer
import logging
logger = logging.getLogger(__name__)


@api_view(["POST"])
def search_incident(request):
    """
    Search for an incident by its ID.
    This API endpoint allows authenticated users to search for an incident report
    by providing the incident ID. It returns the incident details if found and
    associated with the requesting user.
    Args:
        request (Request): The HTTP request object containing incident_id in the request data.
    Returns:
        Response: A JSON response with the following possible outcomes:
            - Success (200): Incident details in JSON format.
            - Incident not found (404): {"error": "Incident not found"}
    """
    serializer = IncidentSearchSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    incident_id = serializer.validated_data["incident_id"]

    try:
        incident = Incident.objects.get(
            incident_id=incident_id,
            created_by=request.user
        )
    except Incident.DoesNotExist:
        logger.warning(f"Incident {incident_id} not found for user: {request.user.email}")
        return Response(
            {"error": "Incident not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    logger.info(f"Incident {incident_id} searched by user: {request.user.email}")
    return Response(IncidentSerializer(incident).data)
