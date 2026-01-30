import time
from celery import shared_task
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from incident_management_app.models import Incident
from incident_management_app.utils import minio_client, ensure_bucket, generate_incident_pdf
from django.core.exceptions import PermissionDenied
from django.conf import settings
from datetime import timedelta
import logging
logger = logging.getLogger(__name__)

def send_progress(task_id, progress, message, extra= None):
    """
    Send progress update to WebSocket clients.
    This function sends progress updates related to a specific task to connected WebSocket clients
    using Django Channels. It constructs a message containing the progress percentage, a message,
    and any additional data provided, and sends it to the appropriate channel group based on the task ID.
    Args:
        task_id (str): The unique identifier of the task.
        progress (int): The current progress percentage (0-100).
        message (str): A message describing the current state of the task.
        extra (dict, optional): Additional data to include in the message. Defaults to None.
    Returns:
        None
    """
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f"print_{task_id}",
        {
            "type": "progress.update",
            "data":{
                "progress": progress,
                "message": message,
                **(extra or {}),
            }
        }
    )
    logger.info(f"Progress : {progress}%. Message: {message}")
    

@shared_task(bind=True)
def print_incident_report(self, incident_id, request_user_id):
    """
    Asynchronous task to print an incident report.
    This Celery task handles the process of generating and uploading a PDF report for a specific incident.
    It fetches the incident data, generates a PDF, uploads it to a MinIO bucket, and sends progress updates
    to connected WebSocket clients throughout the process.
    Args:
        self (Task): The Celery task instance.
        incident_id (int): The ID of the incident to be printed.
        request_user_id (int): The ID of the user who initiated the print request.
    Returns:
        dict: A dictionary containing the status of the task and the file URL if successful.
    """
    task_id = self.request.id

    send_progress(task_id, 10, "Fetching incident data")

    try:
        incident = Incident.objects.get(
            incident_id=incident_id,
            created_by_id=request_user_id,   # 🔒 USER SCOPED
        )
        logger.info(f"User {request_user_id} fetching the Incidents.")
    except Incident.DoesNotExist:
        send_progress(task_id, 100, "Incident not found or access denied")
        return {"status": "failed"}

    time.sleep(0.5)

    send_progress(task_id, 40, "Formatting report")
    pdf_buffer = generate_incident_pdf(incident)
    time.sleep(0.5)

    send_progress(task_id, 70, "Uploading report")

    bucket = settings.MINIO_BUCKET
    ensure_bucket(bucket)

    object_name = f"{incident.incident_id}.pdf"

    minio_client.put_object(
        bucket,
        object_name,
        pdf_buffer,
        length=-1,
        part_size=10 * 1024 * 1024,
        content_type="application/pdf",
    )

    # file_url = (
    #     f"http://{settings.MINIO_ENDPOINT}/"
    #     f"{bucket}/{object_name}"
    # )
    file_url = minio_client.get_presigned_url(
    method="GET",
    bucket_name=bucket,
    object_name=object_name,
    expires=timedelta(hours=1)  # URL valid for 1 hour
)

    send_progress(
        task_id,
        100,
        "Report ready",
        extra={"file_url": file_url},
    )

    return {
        "status": "completed",
        "file_url": file_url,
    }