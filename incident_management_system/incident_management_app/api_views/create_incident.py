from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from incident_management_app.serializers import IncidentSerializer
import logging
logger = logging.getLogger(__name__)


@api_view(["POST"])
def create_incident(request):
    """ 
    Create a new incident report.
    This API endpoint allows authenticated users to create a new incident report by providing
    necessary details such as title, description, severity, and location. The incident is
    associated with the user who created it.
    Args:
        request (Request): The HTTP request object containing incident details in the request data.
    Returns:
        Response: A JSON response with the following possible outcomes:
            - Success (201): Incident details in JSON format.
            - Validation error (400): {"error": "<error_message>"}
    """
    try:
        serializer = IncidentSerializer(
            data=request.data,
            context={"request": request} # Pass request to serializer for created_by field
        )

        if serializer.is_valid():
            serializer.save()
            logger.info(f"Incident created with ID: {serializer.data.get('incident_id')} by user: {request.user.email}")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    except Exception as e:
        logger.error(f"Exception : {e}")

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

