# Django: api/views.py
from datetime import datetime

from django.http import JsonResponse


def status(request):
    """Headless view: no template, just a Python dict returned as JSON."""
    data = {
        "status": "ok",
        "center": "NTC Remote Command Center",
        "employee_count": 12,
        "active_sessions": 3,
        "server_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    return JsonResponse(data)
