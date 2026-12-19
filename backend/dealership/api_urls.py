from django.urls import path
from . import api_views
urlpatterns = [
    path("dealers/", api_views.dealers),
    path("dealers/<int:dealer_id>/", api_views.dealer_detail),
    path("dealers/<int:dealer_id>/reviews/", api_views.dealer_reviews),
    path("car-makes/", api_views.car_makes),
    path("analyze-review/", api_views.analyze_review),
    path("auth/register/", api_views.register_user),
    path("auth/login/", api_views.login_user),
    path("auth/logout/", api_views.logout_user),
]
