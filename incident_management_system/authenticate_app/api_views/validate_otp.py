from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from authenticate_app.models import PasswordResetToken

@api_view(["POST"])
@permission_classes([AllowAny])
def validate_reset_token(request):
    """
    Validate password reset token.
    This API endpoint allows users to validate a password reset token by providing the token
    and their email. It checks if the token exists, is associated with the user, and is not expired.
    Args:
        request (Request): The HTTP request object containing reset_token and email in the request data.
    Returns:
        Response: A JSON response with the following possible outcomes:
            - Success (200): {"message": "Token is valid", "email": "<user_email>"}
            - Invalid token (404): {"error": "Invalid token"}
            - Expired token (400): {"error": "Token has expired"}
    """
    token = request.data.get("reset_token")
    email= request.data.get("email")

    if not token:
        return Response(
            {"error": "reset_token is required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        token_obj = PasswordResetToken.objects.get(token=token)
    except PasswordResetToken.DoesNotExist:
        return Response(
            {"error": "Invalid token"},
            status=status.HTTP_404_NOT_FOUND
        )

    #check token belongs to same user or not,
    if token_obj.user.email != email:
        return Response(
            {"error": "Invalid OTP."},
            status=status.HTTP_400_BAD_REQUEST
        )
    # Check if token is expired
    if token_obj.expires_at < timezone.now():
        return Response(
            {"error": "Token has expired"},
            status=status.HTTP_400_BAD_REQUEST
        )

    return Response(
        {"message": "Token is valid", "email": token_obj.user.email},
        status=status.HTTP_200_OK
    )
