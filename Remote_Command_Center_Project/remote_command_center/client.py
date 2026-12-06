# Tkinter: client.py  (Remote Command Center - admin tool)
import tkinter as tk
from tkinter import ttk

import requests

# Must match the address/port printed by `python manage.py runserver`
API_URL = "http://127.0.0.1:8000/api/status/"


def refresh():
    """Call the Django endpoint and show the returned data in the window."""
    try:
        r = requests.get(API_URL, timeout=5)

        # Only trust the body if the request actually succeeded
        if r.status_code == 200:
            data = r.json()  # JSON text -> Python dict
            status_label.config(text=data["status"].upper(), foreground="green")
            center_label.config(text=data["center"])
            employees_label.config(text=str(data["employee_count"]))
            sessions_label.config(text=str(data["active_sessions"]))
            time_label.config(text=data["server_time"])
            message_label.config(text="Data received from Django server.")
        else:
            show_error(f"Server error: HTTP {r.status_code}")

    except requests.exceptions.ConnectionError:
        show_error("Server unreachable - is `runserver` running?")
    except requests.exceptions.Timeout:
        show_error("Request timed out.")
    except (ValueError, KeyError):
        show_error("Unexpected response from server.")


def show_error(message):
    """Reset the displayed values and show a friendly error instead of crashing."""
    status_label.config(text="OFFLINE", foreground="red")
    for lbl in (center_label, employees_label, sessions_label, time_label):
        lbl.config(text="-")
    message_label.config(text=message)


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Remote Command Center")
root.geometry("460x330")
root.resizable(False, False)

frame = ttk.Frame(root, padding=20)
frame.pack(fill="both", expand=True)

ttk.Label(frame, text="Remote Command Center",
          font=("Segoe UI", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 15))

rows = ["Server status:", "Center:", "Employee count:", "Active sessions:", "Server time:"]
for i, text in enumerate(rows, start=1):
    ttk.Label(frame, text=text, font=("Segoe UI", 11)).grid(row=i, column=0, sticky="w", pady=4)

value_font = ("Segoe UI", 11, "bold")
status_label = ttk.Label(frame, text="-", font=value_font)
center_label = ttk.Label(frame, text="-", font=value_font)
employees_label = ttk.Label(frame, text="-", font=value_font)
sessions_label = ttk.Label(frame, text="-", font=value_font)
time_label = ttk.Label(frame, text="-", font=value_font)
for i, lbl in enumerate((status_label, center_label, employees_label,
                         sessions_label, time_label), start=1):
    lbl.grid(row=i, column=1, sticky="w", padx=(10, 0), pady=4)

ttk.Button(frame, text="Refresh", command=refresh).grid(row=6, column=0, columnspan=2, pady=(15, 5))
message_label = ttk.Label(frame, text="Click Refresh to contact the server.",
                          font=("Segoe UI", 9, "italic"))
message_label.grid(row=7, column=0, columnspan=2)

refresh()  # load data once on startup
root.mainloop()
