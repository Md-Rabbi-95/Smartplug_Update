from django.db import models

class House(models.Model):
    name = models.CharField(max_length=100, default="My House")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Room(models.Model):
    house = models.ForeignKey(House, on_delete=models.CASCADE, related_name="rooms")
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.house.name} • {self.name}"


class Device(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="devices")
    name = models.CharField(max_length=150)
    provider = models.CharField(max_length=50, default="tuya")
    device_id = models.CharField(max_length=150, help_text="Cloud/local identifier")
    api_key = models.CharField(max_length=255, help_text="Use hardcoded key for now")
    is_on = models.BooleanField(default=False)
    last_power_w = models.FloatField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("provider", "device_id")

    def __str__(self):
        return f"{self.name} ({self.room.name})"


class PowerLog(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name="logs")
    watts = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device.name} {self.watts}W @ {self.created_at:%Y-%m-%d %H:%M}"
