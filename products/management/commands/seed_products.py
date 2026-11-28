from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils.text import slugify

from products.models import Category, Product

# (name, brand, category, price, stock, rating, description)
PRODUCTS = [
    # Electronics
    ("Wireless Bluetooth Headphones", "SoundWave", "Electronics", "1899.00", 45, "4.5", "Over-ear headphones with noise isolation and 30-hour battery life."),
    ("Smartphone 128GB", "Nova", "Electronics", "12999.00", 25, "4.4", "6.5-inch AMOLED display, 50MP camera and fast charging."),
    ("Portable Power Bank 20000mAh", "VoltPlus", "Electronics", "1299.00", 80, "4.6", "Dual USB output power bank with fast-charge support."),
    ("Mechanical Gaming Keyboard", "KeyForge", "Electronics", "2499.00", 30, "4.7", "RGB backlit keyboard with tactile blue switches."),
    ("27-inch LED Monitor", "ViewMax", "Electronics", "8999.00", 15, "4.3", "Full HD IPS monitor with 75Hz refresh rate."),
    ("Smart Watch Series 5", "Pulse", "Electronics", "3499.00", 40, "4.2", "Heart-rate, sleep tracking and 7-day battery."),
    # Clothing
    ("Men's Cotton Polo Shirt", "UrbanThread", "Clothing", "599.00", 120, "4.3", "Breathable 100% cotton polo shirt in classic fit."),
    ("Women's Denim Jacket", "BlueLine", "Clothing", "1499.00", 60, "4.5", "Classic washed denim jacket with button front."),
    ("Unisex Hoodie", "UrbanThread", "Clothing", "1099.00", 90, "4.6", "Soft fleece-lined pullover hoodie with front pocket."),
    ("Running Shorts", "SprintX", "Clothing", "449.00", 150, "4.1", "Lightweight quick-dry shorts with inner lining."),
    ("Leather Belt", "Crafton", "Clothing", "699.00", 70, "4.0", "Genuine leather belt with brushed metal buckle."),
    # Home & Kitchen
    ("Non-stick Frying Pan 28cm", "ChefMate", "Home & Kitchen", "799.00", 55, "4.4", "Durable non-stick pan, suitable for all stovetops."),
    ("Electric Kettle 1.7L", "HeatWise", "Home & Kitchen", "999.00", 65, "4.5", "Stainless steel kettle with auto shut-off."),
    ("Air Fryer 4.5L", "CrispAir", "Home & Kitchen", "3299.00", 35, "4.8", "Oil-less fryer with digital presets and timer."),
    ("Ceramic Dinnerware Set (16 pcs)", "HomeNest", "Home & Kitchen", "1799.00", 28, "4.2", "Plates, bowls and mugs for a family of four."),
    ("Memory Foam Pillow", "DreamCloud", "Home & Kitchen", "899.00", 85, "4.6", "Contoured pillow that supports neck and shoulders."),
    # Books
    ("Python Crash Course", "No Starch Press", "Books", "1450.00", 40, "4.7", "Hands-on, project-based introduction to Python programming."),
    ("Clean Code", "Prentice Hall", "Books", "1650.00", 22, "4.6", "A handbook of agile software craftsmanship."),
    ("Noli Me Tangere", "Penguin Classics", "Books", "520.00", 50, "4.8", "Jose Rizal's classic novel, English translation."),
    # Sports & Outdoors
    ("Yoga Mat 6mm", "FlexFit", "Sports & Outdoors", "599.00", 100, "4.5", "Non-slip, eco-friendly exercise mat with carry strap."),
    ("Adjustable Dumbbell Set 20kg", "IronCore", "Sports & Outdoors", "2799.00", 18, "4.4", "Adjustable weights with secure collar locks."),
    ("Insulated Water Bottle 1L", "HydroKeep", "Sports & Outdoors", "749.00", 140, "4.7", "Keeps drinks cold for 24 hours or hot for 12."),
    ("Camping Tent (2-person)", "TrailPeak", "Sports & Outdoors", "2399.00", 12, "4.3", "Waterproof, easy-setup dome tent."),
    # Beauty & Personal Care
    ("Vitamin C Facial Serum 30ml", "GlowLab", "Beauty & Personal Care", "649.00", 95, "4.4", "Brightening serum for even skin tone."),
    ("Sunscreen SPF50 100ml", "SunShield", "Beauty & Personal Care", "399.00", 0, "4.5", "Lightweight, non-greasy daily sun protection."),
]


class Command(BaseCommand):
    help = "Seed the database with sample e-commerce products (safe to run repeatedly)."

    def handle(self, *args, **options):
        created = 0
        for name, brand, cat_name, price, stock, rating, desc in PRODUCTS:
            category, _ = Category.objects.get_or_create(
                name=cat_name, defaults={"slug": slugify(cat_name)}
            )
            _, was_created = Product.objects.update_or_create(
                name=name,
                defaults={
                    "brand": brand,
                    "category": category,
                    "price": Decimal(price),
                    "stock": stock,
                    "rating": Decimal(rating),
                    "description": desc,
                    "is_available": stock > 0,
                },
            )
            created += was_created
        self.stdout.write(
            self.style.SUCCESS(
                f"Done. {created} new products created; "
                f"{Product.objects.count()} products in total."
            )
        )
