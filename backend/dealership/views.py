from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Dealer

def home(request):
    dealers = Dealer.objects.all().order_by("state", "name")
    state = request.GET.get("state", "")
    if state:
        dealers = dealers.filter(state__iexact=state)
    return render(request, "dealership/home.html", {"dealers": dealers, "selected_state": state})

def about(request):
    return render(request, "dealership/about.html")

def contact(request):
    return render(request, "dealership/contact.html")

def login_page(request):
    if request.method == "POST":
        user = authenticate(request, username=request.POST.get("username"), password=request.POST.get("password"))
        if user:
            login(request, user)
            return redirect("home")
        messages.error(request, "Invalid username or password.")
    return render(request, "dealership/login.html")

def logout_page(request):
    logout(request)
    return redirect("home")
