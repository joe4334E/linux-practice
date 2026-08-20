# Vista de login
def login(request):
    if request.method == "POST":
        return {"redirect": "/dashboard"}
    return {"template": "login.html"}
