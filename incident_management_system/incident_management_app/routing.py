# routing.py
from django.urls import re_path
from .consumers import PrintProgressConsumer

websocket_urlpatterns = [
    re_path(
        r"ws/print-progress/(?P<task_id>[^/]+)/$",
        PrintProgressConsumer.as_asgi(),
    ),
]
