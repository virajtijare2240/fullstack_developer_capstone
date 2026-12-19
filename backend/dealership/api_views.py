from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Dealer, Review, CarMake
from .serializers import DealerSerializer, ReviewSerializer, CarMakeSerializer

@api_view(["GET"])
def dealers(request):
    qs = Dealer.objects.all().order_by("id")
    state = request.query_params.get("state")
    if state:
        qs = qs.filter(state__iexact=state)
    return Response(DealerSerializer(qs, many=True).data)

@api_view(["GET"])
def dealer_detail(request, dealer_id):
    try:
        dealer = Dealer.objects.get(pk=dealer_id)
    except Dealer.DoesNotExist:
        return Response({"error": "Dealer not found"}, status=404)
    return Response(DealerSerializer(dealer).data)

@api_view(["GET", "POST"])
def dealer_reviews(request, dealer_id):
    try:
        dealer = Dealer.objects.get(pk=dealer_id)
    except Dealer.DoesNotExist:
        return Response({"error": "Dealer not found"}, status=404)
    if request.method == "GET":
        return Response(ReviewSerializer(dealer.reviews.all().order_by("-created_at"), many=True).data)
    serializer = ReviewSerializer(data={**request.data, "dealer": dealer.id})
    if serializer.is_valid():
        review = serializer.save(user=request.user if request.user.is_authenticated else None)
        return Response(ReviewSerializer(review).data, status=201)
    return Response(serializer.errors, status=400)

@api_view(["GET"])
def car_makes(request):
    return Response(CarMakeSerializer(CarMake.objects.all().order_by("make"), many=True).data)

@api_view(["POST"])
def analyze_review(request):
    text = str(request.data.get("review", "")).lower()
    if not text.strip():
        return Response({"error": "review is required"}, status=400)
    positive = ["fantastic", "great", "good", "excellent", "happy", "love", "helpful", "amazing", "wonderful"]
    negative = ["bad", "poor", "hate", "awful", "terrible", "slow", "rude", "worst"]
    p = sum(word in text for word in positive)
    n = sum(word in text for word in negative)
    sentiment = "positive" if p > n else "negative" if n > p else "neutral"
    return Response({"review": request.data.get("review"), "sentiment": sentiment,
                     "scores": {"positive": p, "negative": n, "neutral": int(p == n)}})

@api_view(["POST"])
def register_user(request):
    username = request.data.get("username", "").strip()
    password = request.data.get("password", "")
    if not username or not password:
        return Response({"error": "username and password are required"}, status=400)
    if User.objects.filter(username=username).exists():
        return Response({"error": "username already exists"}, status=400)
    user = User.objects.create_user(username=username, password=password,
        first_name=request.data.get("first_name", ""), last_name=request.data.get("last_name", ""),
        email=request.data.get("email", ""))
    return Response({"id": user.id, "username": user.username}, status=201)

@api_view(["POST"])
def login_user(request):
    user = authenticate(username=request.data.get("username"), password=request.data.get("password"))
    if user is None:
        return Response({"error": "Invalid credentials"}, status=400)
    login(request, user)
    return Response({"message": "Logged in", "username": user.username})

@api_view(["POST"])
def logout_user(request):
    logout(request)
    return Response({"message": "Logged out"})
