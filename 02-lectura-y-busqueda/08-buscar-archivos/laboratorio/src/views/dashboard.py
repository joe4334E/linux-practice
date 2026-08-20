# Vista del dashboard
def dashboard(request):
    return {"template": "dashboard.html", "user": request.user}
