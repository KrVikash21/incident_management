from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO

def generate_incident_pdf(incident):
    """
    Generate a PDF report for the given incident.
    Args:
        incident (Incident): The incident object containing details to be included in the report.
    Returns:
        BytesIO: A buffer containing the generated PDF data.
    """
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)

    c.setFont("Helvetica", 12)
    y = 800

    def line(text):
        """Helper function to draw a line of text and move down."""
        nonlocal y
        c.drawString(50, y, text)
        y -= 20

    line(f"Incident Report")
    line("=" * 50)
    line(f"Incident ID: {incident.incident_id}")
    line(f"Type: {incident.incident_type}")
    line(f"Reporter: {incident.reporter_name}")
    line(f"Priority: {incident.priority}")
    line(f"Status: {incident.status}")
    line("")
    line("Details:")
    line(incident.incident_details)

    c.showPage()
    c.save()

    buffer.seek(0)
    return buffer

from minio import Minio
from django.conf import settings

minio_client = Minio(
    endpoint=settings.MINIO_ENDPOINT,
    access_key=settings.MINIO_ACCESS_KEY,
    secret_key=settings.MINIO_SECRET_KEY,
    secure=settings.MINIO_USE_SSL,
)

def ensure_bucket(bucket_name):
    """Ensure that the specified MinIO bucket exists; create it if it does not."""
    if not minio_client.bucket_exists(bucket_name):
        minio_client.make_bucket(bucket_name)
