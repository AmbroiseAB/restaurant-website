import os
import django
from decimal import Decimal
from django.core.files.base import ContentFile
import urllib.request

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mrsix.settings')
django.setup()

from core.models import Category, MenuItem, Workspace
from django.contrib.auth.models import User

def fetch_image(keyword):
    # Using generic food image fetching service
    url = f"https://loremflickr.com/400/300/food,{keyword}/all"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        response = urllib.request.urlopen(req, timeout=15)
        return ContentFile(response.read())
    except Exception as e:
        print(f"Warning: Failed to fetch image for {keyword}: {e}")
        return None

def seed():
    print("Clearing database...")
    from core.models import Booking
    Booking.objects.all().delete()
    Category.objects.all().delete()
    Workspace.objects.all().delete()
    User.objects.filter(username='admin').delete()
    
    print("Creating superuser...")
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')

    print("Creating Categories...")
    mains = Category.objects.create(name="Mains", slug="mains")
    drinks = Category.objects.create(name="Beverages", slug="beverages")
    desserts = Category.objects.create(name="Desserts", slug="desserts")
    starters = Category.objects.create(name="Starters", slug="starters")

    print("Creating Menu Items with images...")
    
    menu_data = [
        (starters, "Truffle Fries", "Crispy fries tossed in truffle oil and parmesan.", '2500', "fries"),
        (starters, "Caesar Salad", "Crisp romaine, house-made croutons, parmesan, classic dressing.", '3500', "salad"),
        (starters, "Bruschetta", "Grilled artisanal bread topped with fresh tomatoes, basil, and garlic.", '3000', "bruschetta"),
        
        (mains, "The Classic Mr. Six Burger", "Juicy Angus beef patty, melted aged cheddar, crisp lettuce.", '5500', "burger"),
        (mains, "Grilled Atlantic Salmon", "Served with roasted asparagus and lemon butter sauce.", '12000', "salmon"),
        (mains, "Filet Mignon", "8oz tenderloin steak, mashed potatoes, and red wine reduction.", '18000', "steak"),
        (mains, "Mushroom Risotto", "Creamy Arborio rice with wild mushrooms and truffle essence.", '8500', "risotto"),
        
        (drinks, "Artisan Lemonade", "Freshly squeezed lemons with a hint of mint and agave nectar.", '2000', "lemonade"),
        (drinks, "Tropical Iced Tea", "House-brewed black tea with passionfruit.", '1500', "icedtea"),
        (drinks, "House Red Wine", "Glass of our premium selection Cabernet Sauvignon.", '4500', "redwine"),
        (drinks, "Sparkling Water", "Large bottle of San Pellegrino.", '2500', "waterglass"),
        
        (desserts, "Vanilla Bean Panna Cotta", "Silky Italian custard with fresh mixed berries.", '3500', "pannacotta"),
        (desserts, "Chocolate Lava Cake", "Warm chocolate cake with a molten center.", '4500', "lavacake"),
        (desserts, "Classic Tiramisu", "Espresso-soaked ladyfingers with mascarpone cream.", '4000', "tiramisu")
    ]

    for cat, name, desc, price, keyword in menu_data:
        item = MenuItem.objects.create(
            category=cat, name=name, description=desc, price=Decimal(price)
        )
        print(f"Fetching image for {name} ({keyword})...")
        img_content = fetch_image(keyword)
        if img_content:
            item.image.save(f"{keyword}.jpg", img_content)

    print("Creating Event Spaces...")
    ws1 = Workspace.objects.create(
        name="The Intimate Room",
        description="Perfect for small, private family dinners or confidential business meetings. Very isolated and quiet.",
        price_per_hour=Decimal('25000'),
        features="Seats up to 8 guests\nPrivate Waitstaff\nAmbient Lighting"
    )
    with open(r'C:\Users\hp\.gemini\antigravity\brain\aefacfa0-e568-44e5-8d02-ff8fbae65603\small_private_room_1774482902101.png', 'rb') as f:
        ws1.image.save('small_private_room.png', ContentFile(f.read()))

    ws2 = Workspace.objects.create(
        name="The Semi-Private Section",
        description="A cordoned off elevated section of the main dining hall, offering the atmosphere of the restaurant with exclusivity.",
        price_per_hour=Decimal('50000'),
        features="Seats up to 15 guests\nCurtained Privacy\nDirect Bar Access"
    )
    with open(r'C:\Users\hp\.gemini\antigravity\brain\aefacfa0-e568-44e5-8d02-ff8fbae65603\restaurant_interior_1774482386593.png', 'rb') as f:
        ws2.image.save('restaurant_interior.png', ContentFile(f.read()))

    ws3 = Workspace.objects.create(
        name="The Crystal Banquet Hall",
        description="A beautiful mid-sized hall designed for corporate dinners, medium parties, and elegant celebrations.",
        price_per_hour=Decimal('100000'),
        features="Seats up to 30 guests\nPresentation Screen\nCustomizable Menu"
    )
    with open(r'C:\Users\hp\.gemini\antigravity\brain\aefacfa0-e568-44e5-8d02-ff8fbae65603\medium_banquet_room_1774482916408.png', 'rb') as f:
        ws3.image.save('medium_banquet_room.png', ContentFile(f.read()))

    ws4 = Workspace.objects.create(
        name="The Grand Ballroom",
        description="Our most luxurious sweeping offering, featuring grand chandeliers, tall ceilings, and a large stage for weddings and galas.",
        price_per_hour=Decimal('250000'),
        features="Seats up to 100 guests\nDance Floor\nFull Audio System\nDedicated Event Coordinator"
    )
    with open(r'C:\Users\hp\.gemini\antigravity\brain\aefacfa0-e568-44e5-8d02-ff8fbae65603\grand_ballroom_1774483185483.png', 'rb') as f:
        ws4.image.save('grand_ballroom.png', ContentFile(f.read()))

    print("Seeding complete!")

if __name__ == '__main__':
    seed()
