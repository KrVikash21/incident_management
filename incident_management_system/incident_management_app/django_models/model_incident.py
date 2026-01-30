import random
from django.db import models
from django.utils import timezone
from authenticate_app.models import User


class Incident(models.Model):

    INCIDENT_TYPE_CHOICES = (
        ("Enterprise", "Enterprise"),
        ("Government", "Government"),
    )

    PRIORITY_CHOICES = (
        ("High", "High"),
        ("Medium", "Medium"),
        ("Low", "Low"),
    )

    STATUS_CHOICES = (
        ("Open", "Open"),
        ("In Progress", "In Progress"),
        ("Closed", "Closed"),
    )

    incident_id = models.CharField(max_length=20, unique=True, editable=False)

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="incidents"
    )

    incident_type = models.CharField(
        max_length=20,
        choices=INCIDENT_TYPE_CHOICES
    )

    reporter_name = models.CharField(max_length=150)

    incident_details = models.TextField()

    reported_at = models.DateTimeField(default=timezone.now)

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES
    )

    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default="Open"
    )

    class Meta:
        ordering = ["-reported_at"]

    def save(self, *args, **kwargs):
        if not self.incident_id:
            self.incident_id = self.generate_incident_id()
        super().save(*args, **kwargs)

    def generate_incident_id(self):
        year = timezone.now().year
        while True:
            random_number = random.randint(10000, 99999)
            incident_id = f"RMG{random_number}{year}"
            if not Incident.objects.filter(incident_id=incident_id).exists():
                return incident_id

    def __str__(self):
        return self.incident_id
