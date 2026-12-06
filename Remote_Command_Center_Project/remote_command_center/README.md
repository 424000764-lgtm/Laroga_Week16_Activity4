# Remote Command Center (Week 16)

1. `pip install -r requirements.txt`  (Tkinter ships with Python; on Ubuntu: `sudo apt install python3-tk`)
2. `python manage.py migrate`
3. `python manage.py runserver`  -> test http://127.0.0.1:8000/api/status/ in a browser
4. In a second terminal: `python client.py`

Files: `api/views.py` (JsonResponse view), `api/urls.py` + `command_center/urls.py` (routing), `client.py` (Tkinter + requests).
