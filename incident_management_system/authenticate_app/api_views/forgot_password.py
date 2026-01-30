from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from authenticate_app.models import User, PasswordResetToken
from authenticate_app.serializers import (
    ForgotPasswordSerializer
)
import uuid
from datetime import timedelta
import logging
logger = logging.getLogger(__name__)

@api_view(["POST"])
@permission_classes([AllowAny])
def forgot_password(request):
    """
    Handle password reset requests by generating a reset token for the user's email.

    This API endpoint allows users to request a password reset by providing their email address.
    If the email exists in the system, a unique reset token is generated and stored in the database
    with an expiration time of 30 minutes. The token is returned in the response for further use
    in the password reset process.

    Args:
        request (Request): The HTTP request object containing the email in the request data.

    Returns:
        Response: A JSON response with the following possible outcomes:
            - Success (200): {"message": "Password reset token generated", "reset_token": "<token>"}
            - User not found (404): {"error": "User not found"}
    """
    serializer = ForgotPasswordSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    try:
        user = User.objects.get(email=serializer.validated_data["email"])
        logger.info(f"Password reset requested for user: {user.email}")
    except User.DoesNotExist:
        return Response(
            {"error": "User not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    token = uuid.uuid4().hex
    PasswordResetToken.objects.create(
        user=user,
        token=token,
        expires_at=timezone.now() + timedelta(minutes=30)
    )
    logger.info(f"Password reset token created for user: {user.email}")

    return Response({
        "message": "Password reset token generated",
        "reset_token": token
    })
