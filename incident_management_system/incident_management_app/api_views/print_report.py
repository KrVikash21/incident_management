from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from incident_management_app.tasks import print_incident_report

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def print_incident(request, incident_id):
    """
    Initiate printing of an incident report.
    This API endpoint allows authenticated users to initiate the printing of an incident report
    by providing the incident ID. The printing process is handled asynchronously using Celery.
    Args:
        request (Request): The HTTP request object.
        incident_id (int): The ID of the incident to be printed.
    Returns:
        Response: A JSON response containing the task ID of the print job.
    """
    task = print_incident_report.delay(incident_id, request.user.id)

    return Response({
        "task_id": task.id,
        "message": "Print job started"
    })
