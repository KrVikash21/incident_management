from django.utils import timezone
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from authenticate_app.serializers import (
    LoginSerializer,
)

import logging
logger = logging.getLogger(__name__)


@api_view(["POST"])
@permission_classes([AllowAny])
def login_user(request):
    """
    Authenticate a user and provide JWT tokens for session management.

    This API endpoint allows users to log in by providing their email and password.
    Upon successful authentication, it generates and returns a pair of JWT tokens:
    a refresh token and an access token. 

    Args:
        request (Request): The HTTP request object containing the email and password in the request data.

    Returns:
        Response: A JSON response with the following possible outcomes:
            - Success (200): {"refresh": "<refresh_token>", "access": "<access_token>"}
            - Invalid credentials (401): {"error": "Invalid credentials"}
    """
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user = authenticate(
        email=serializer.validated_data["email"],
        password=serializer.validated_data["password"]
    )
    logger.info(f"Login attempt for user: {serializer.validated_data['email']}")

    if not user:
        logger.warning(f"Failed login attempt for user: {serializer.validated_data['email']}")
        return Response(
            {"error": "Invalid credentials"},
            status=status.HTTP_401_UNAUTHORIZED
        )

    refresh = RefreshToken.for_user(user)

    return Response({
        "refresh": str(refresh),
        "access": str(refresh.access_token)
    })