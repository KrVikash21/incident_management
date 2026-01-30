from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework import status
from authenticate_app.models import User, PasswordResetToken
from django.contrib.auth.hashers import make_password

@api_view(["POST"])
@permission_classes([AllowAny])
def reset_password(request):
    """
    Reset user password using reset token.
    This API endpoint allows users to reset their password by providing their email,
    a valid reset token, and the new password. The token is validated for existence
    and expiration before updating the user's password in the database. 
    Args:
        request (Request): The HTTP request object containing email, reset_token,
                           password, and confirm_password in the request data.
    Returns:
        Response: A JSON response with the following possible outcomes:
            - Success (200): {"message": "Password reset successful"}
            - User not found (404): {"error": "User not found"}
            - Invalid token (404): {"error": "Invalid token"}
            - Expired token (400): {"error": "Token has expired"}
    """
    data = request.data
    email = data.get("email")
    password = data.get("password")
    confirm_password = data.get("confirm_password")
    try:
        token = data.get("reset_token")
    except:
        old_password = data.get("old_password")
        user= authenticate(email=email, password=old_password)
        if user and password==confirm_password:
            user.password= make_password(password)
            return Response(
                {"message": "Password reset successful"},
                status=status.HTTP_200_OK
            )
        else:
            return Response(
            {"error": "Something wrong happened!"},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Validate required fields
    if not all([email, token, password, confirm_password]):
        return Response(
            {"error": "All fields are required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    if password != confirm_password:
        return Response(
            {"error": "Passwords do not match"},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Validate user
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response(
            {"error": "User not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    # Validate token
    try:
        token_obj = PasswordResetToken.objects.get(user=user, token=token)
    except PasswordResetToken.DoesNotExist:
        return Response(
            {"error": "Invalid token"},
            status=status.HTTP_404_NOT_FOUND
        )

    # Check expiration
    if token_obj.expires_at < timezone.now():
        return Response(
            {"error": "Token has expired"},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Update password
    user.password = make_password(password)
    user.save()

    # Optionally, delete token so it cannot be reused
    token_obj.delete()

    return Response(
        {"message": "Password reset successful"},
        status=status.HTTP_200_OK
    )
