from django.contrib import admin
from .models import House, Room, Device, PowerLog

@admin.register(House)
class HouseAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("name", "house")
    list_filter = ("house",)
    search_fields = ("name",)

@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ("name", "room", "is_on", "last_power_w", "last_updated")
    list_filter = ("room", "provider", "is_on")
    search_fields = ("name", "device_id")

@admin.register(PowerLog)
class PowerLogAdmin(admin.ModelAdmin):
    list_display = ("device", "watts", "created_at")
    list_filter = ("device",)
