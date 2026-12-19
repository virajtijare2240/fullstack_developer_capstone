
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Dealer, Review


def home(request):
    dealers = Dealer.objects.all().order_by("state", "name")
    state = request.GET.get("state", "")
    if state:
        dealers = dealers.filter(state__iexact=state)

    return render(request, "dealership/home.html", {
        "dealers": dealers,
        "selected_state": state,
    })


def about(request):
    return render(request, "dealership/about.html")


def contact(request):
    return render(request, "dealership/contact.html")


def login_page(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password"),
        )

        if user:
            login(request, user)
            return redirect("home")

        messages.error(request, "Invalid username or password.")

    return render(request, "dealership/login.html")


def logout_page(request):
    logout(request)
    return redirect("home")


def dealer_detail(request, dealer_id):
    dealer = get_object_or_404(Dealer, pk=dealer_id)
    reviews = dealer.reviews.all().order_by("-created_at")

    return render(request, "dealership/dealer_detail.html", {
        "dealer": dealer,
        "reviews": reviews,
    })


def review_create(request, dealer_id):
    dealer = get_object_or_404(Dealer, pk=dealer_id)

    if request.method == "POST":
        name = (
            request.POST.get("name")
            or (request.user.username if request.user.is_authenticated else "Guest")
        ).strip()

        review_text = request.POST.get("review", "").strip()

        if not name or not review_text:
            messages.error(request, "Please enter your name and review.")
        else:
            Review.objects.create(
                dealer=dealer,
                name=name,
                review=review_text,
                user=request.user if request.user.is_authenticated else None,
            )
            messages.success(request, "Review posted successfully!")
            return redirect("dealer_detail", dealer_id=dealer.id)

    return render(request, "dealership/review_form.html", {
        "dealer": dealer,
    })
