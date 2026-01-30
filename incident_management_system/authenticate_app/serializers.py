from rest_framework import serializers
from .models import User , ACCOUNT_TYPE_CHOICES
import logging
logger = logging.getLogger(__name__)


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    account_type = serializers.ChoiceField(choices=[x[0] for x in ACCOUNT_TYPE_CHOICES], required=True)

    class Meta:
        model = User
        fields = [
            "account_type",
            "first_name",
            "last_name",
            "email",
            "password",
            "phone_number",
            "address",
            "pincode",
            "city",
            "state",
            "country",
        ]

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            logger.warning(f"Attempt to register with existing email: {value}")
            raise serializers.ValidationError("Email already exists")
        return value

    def validate(self, attrs):
        # Ensure required fields are present
        required_fields = ["first_name", "last_name", "email", "password", "account_type"]
        for field in required_fields:
            if not attrs.get(field):
                raise serializers.ValidationError({field: "This field is required."})
        return attrs


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()
