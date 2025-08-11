from django.core.management.base import BaseCommand
from django.utils import timezone
from dashboard.models import Device, PowerLog

class Command(BaseCommand):
    help = "Poll current power from devices and log to PowerLog"

    def handle(self, *args, **options):
        count = 0
        for d in Device.objects.all():
            watts = d.last_power_w  # replace with real polling if you have it
            if watts is None:
                continue
            PowerLog.objects.create(device=d, watts=watts, created_at=timezone.now())
            count += 1
        self.stdout.write(self.style.SUCCESS(f"Logged power for {count} devices"))
