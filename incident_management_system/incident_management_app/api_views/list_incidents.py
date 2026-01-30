from rest_framework.decorators import api_view
from rest_framework.response import Response
from incident_management_app.models import Incident
from incident_management_app.serializers import IncidentSerializer
from rest_framework import status
import logging
logger = logging.getLogger(__name__)

@api_view(["GET"])
def list_incidents(request):
    """
    List all incidents created by the authenticated user.
    This API endpoint allows authenticated users to retrieve a list of all incident reports
    they have created. Each incident includes details such as title, description, severity,
    location, and timestamps.   

        Args:
            request (Request): The HTTP request object.
        Returns:
            Response: A JSON response with the following possible outcomes:
                - Success (200): List of incidents in JSON format.
                - Error (500): {"error": "Something wrong happened!"}
    """

    try:
        incidents = Incident.objects.filter(created_by=request.user)
        serializer = IncidentSerializer(incidents, many=True)
        logger.info(f"User {request.user.email} listed their incidents.")
        return Response(data={"incidents": serializer.data})
    except Exception as e:
        logger.error(f"Exception : {e}")
    return Response(data={"Error" :  "Something wrong happend!"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
