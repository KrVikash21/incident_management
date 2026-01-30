from django.urls import path
from authenticate_app.api_views import register_user, login_user, forgot_password, validate_reset_token,reset_password

urlpatterns = [
    path("register", register_user),
    path("login", login_user),
    path("forgot_password", forgot_password),
    path("validate_otp", validate_reset_token),
    path("reset_password", reset_password),
]
