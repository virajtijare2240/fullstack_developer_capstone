from rest_framework import serializers
from .models import Dealer, Review, CarMake

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ["id", "dealer", "name", "review", "created_at"]

class DealerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dealer
        fields = ["id", "name", "city", "state", "address", "phone", "email", "image_url"]

class CarMakeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarMake
        fields = ["id", "make", "models"]
