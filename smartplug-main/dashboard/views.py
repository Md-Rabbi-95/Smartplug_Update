from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from django.db import transaction
from django.utils import timezone
from django.conf import settings

from .models import House, Room, Device, PowerLog

# If you already have tuya helpers, wire them here.
# We'll stub a provider service, and you can plug your tuya_monitor logic.

def ensure_seed_data():
    """Create one house, one room, and the hardcoded device if DB is empty."""
    if not House.objects.exists():
        house = House.objects.create(name="My House")
        room = Room.objects.create(house=house, name="Living Room")
        Device.objects.create(
            room=room,
            name=settings.SMARTPLUG_DEVICE_NAME or "Living Plug",
            provider=settings.SMARTPLUG_PROVIDER,
            device_id=settings.SMARTPLUG_DEVICE_ID,
            api_key=settings.SMARTPLUG_API_KEY,
            is_on=False,
        )

def _provider_switch(device: Device, turn_on: bool) -> bool:
    """
    Implement provider-specific on/off here.
    For now, pretend success; integrate with your existing Tuya code where you
    currently switch/read the plug. Keep hardcoded API usage inside this block.
    """
    # TODO: integrate your real switching code (e.g., tinytuya / cloud API)
    # Example outline:
    # result = tuya_client.switch(device.device_id, api_key=device.api_key, on=turn_on)
    # return result.success
    return True

def _provider_read_power(device: Device) -> float | None:
    """
    Implement provider-specific power read here.
    """
    # TODO: integrate your real telemetry code and return watts (float)
    # Example stub: return a random-ish number or last known
    return device.last_power_w


def house_overview(request):
    ensure_seed_data()
    house = House.objects.prefetch_related("rooms__devices").first()
    return render(request, "dashboard/house.html", {"house": house})


def room_detail(request, room_id: int):
    room = get_object_or_404(Room.objects.prefetch_related("devices"), pk=room_id)
    return render(request, "dashboard/room_detail.html", {"room": room})


def device_detail(request, device_id: int):
    device = get_object_or_404(Device, pk=device_id)
    # best-effort latest 30 logs for sparkline
    logs = list(device.logs.order_by("-created_at").values("created_at", "watts")[:30])
    logs.reverse()
    return render(request, "dashboard/device_detail.html", {"device": device, "logs": logs})


from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
@transaction.atomic
def api_toggle_device(request, device_id: int):
    if request.method != "POST":
        return HttpResponseBadRequest("POST required")
    device = get_object_or_404(Device, pk=device_id)
    want = request.POST.get("on")
    if want not in {"0", "1"}:
        return HttpResponseBadRequest("Missing 'on' (0/1)")
    turn_on = want == "1"
    ok = _provider_switch(device, turn_on)
    if not ok:
        return JsonResponse({"ok": False, "error": "provider_failed"}, status=502)
    device.is_on = turn_on
    device.last_updated = timezone.now()
    device.save(update_fields=["is_on", "last_updated"])
    return JsonResponse({"ok": True, "is_on": device.is_on})

@csrf_exempt
def api_device_power(request, device_id: int):
    device = get_object_or_404(Device, pk=device_id)
    watts = _provider_read_power(device)
    if watts is not None:
        device.last_power_w = watts
        device.save(update_fields=["last_power_w", "last_updated"])
        PowerLog.objects.create(device=device, watts=watts)
    return JsonResponse({"ok": True, "watts": watts})