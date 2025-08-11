from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.house_overview, name="house"),
    path("room/<int:room_id>/", views.room_detail, name="room_detail"),
    path("device/<int:device_id>/", views.device_detail, name="device_detail"),
    # lightweight JSON endpoints for UI
    path("api/device/<int:device_id>/toggle/", views.api_toggle_device, name="api_toggle_device"),
    path("api/device/<int:device_id>/power/", views.api_device_power, name="api_device_power"),
]
