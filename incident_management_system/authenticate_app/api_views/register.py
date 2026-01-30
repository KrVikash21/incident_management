from django.utils import timezone
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from authenticate_app.models import User, PasswordResetToken
from authenticate_app.serializers import (
    UserRegistrationSerializer,
    LoginSerializer,
    ForgotPasswordSerializer
)

import uuid
from datetime import timedelta
import logging
logger = logging.getLogger(__name__)

@api_view(["POST"])
@permission_classes([AllowAny])
def register_user(request):
    """
    Register a new user in the system.
    This API endpoint allows new users to create an account by providing necessary details
    such as first name, last name, email, password, and other optional information.
    The password is hashed before storing it in the database for security.  
    Args:
        request (Request): The HTTP request object containing user details in the request data.
    Returns:
        Response: A JSON response with the following possible outcomes:
            - Success (201): {"message": "User registered successfully"}
            - Validation error (400): {"error": "<error_message>"}
    """

    payload = UserRegistrationSerializer(data=request.data)
    if payload.is_valid():
        validated_data = payload.validated_data
        if validated_data.get("password") != request.data.get("confirm_password"):
            logger.warning(f"Password mismatch during registration for email: {validated_data.get('email')}")
            return Response(
                {"error": "Passwords do not match"},
                status=status.HTTP_400_BAD_REQUEST
            )
        # Create user manually, set_password for hashing
        user = User(
            account_type=validated_data.get("account_type"),
            first_name=validated_data.get("first_name"),
            last_name=validated_data.get("last_name"),
            email=validated_data.get("email"),
            phone_number=validated_data.get("phone_number", ""),
            address=validated_data.get("address", ""),
            pincode=validated_data.get("pincode", ""),
            city=validated_data.get("city", ""),
            state=validated_data.get("state", ""),
            country=validated_data.get("country", "")
        )
        
        user.set_password(validated_data.get("password"))
        user.save()
        logger.info(f"New user registered with email: {user.email}")

        return Response(
            {"message": "User registered successfully"},
            status=status.HTTP_201_CREATED
        )

    return Response(payload.errors, status=status.HTTP_400_BAD_REQUEST)