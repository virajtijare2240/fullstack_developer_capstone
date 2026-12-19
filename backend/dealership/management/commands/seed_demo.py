from django.core.management.base import BaseCommand
from dealership.models import Dealer, Review, CarMake

class Command(BaseCommand):
    help = "Create sample dealership data"
    def handle(self, *args, **options):
        data = [
            ("Sunflower Motors", "Wichita", "Kansas", "1200 E Central Ave"),
            ("Prairie Auto Group", "Topeka", "Kansas", "450 SW 10th Ave"),
            ("Lone Star Cars", "Austin", "Texas", "800 Congress Ave"),
            ("Pacific Drive", "San Diego", "California", "210 Harbor Dr"),
        ]
        for name, city, state, address in data:
            dealer, _ = Dealer.objects.get_or_create(name=name, defaults={"city": city, "state": state, "address": address, "phone": "555-0100", "email": "info@example.com"})
            Review.objects.get_or_create(dealer=dealer, name="Alex Morgan", review="Fantastic services and helpful staff.")
        makes = {
            "Toyota": ["Camry", "Corolla", "RAV4"],
            "Honda": ["Civic", "Accord", "CR-V"],
            "Ford": ["F-150", "Mustang", "Escape"],
            "Chevrolet": ["Malibu", "Equinox", "Silverado"],
        }
        for make, models in makes.items():
            CarMake.objects.get_or_create(make=make, defaults={"models": models})
        self.stdout.write(self.style.SUCCESS("Demo dealers, reviews, and car makes are ready."))
