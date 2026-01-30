from rest_framework import serializers
from .models import Incident
import logging
logger = logging.getLogger(__name__)

class IncidentSerializer(serializers.ModelSerializer):
    incident_id = serializers.ReadOnlyField()
    reporter_name = serializers.ReadOnlyField()

    class Meta:
        model = Incident
        fields = [
            "incident_id",
            "incident_type",
            "reporter_name",
            "incident_details",
            "reported_at",
            "priority",
            "status",
        ]
        read_only_fields = ["reported_at"]

    def create(self, validated_data):
        """ 
        Set created_by and reporter_name from request user
        and create incident instance.
          
        """
        user = self.context["request"].user

        validated_data["created_by"] = user
        validated_data["reporter_name"] = user.first_name + " " + user.last_name
        logger.info(f"Creating incident for user: {user.email}")
        return super().create(validated_data)

    def update(self, instance, validated_data):
        """ 
        Upate incident only if not closed
        """
        if instance.status == "Closed":
            logger.warning(f"Attempt to edit closed incident: {instance.incident_id}")
            raise serializers.ValidationError(
                "Closed incidents cannot be edited."
            )
        logger.info(f"Updating incident: {instance.incident_id}")
        return super().update(instance, validated_data)

class IncidentSearchSerializer(serializers.Serializer):
    incident_id = serializers.CharField()
