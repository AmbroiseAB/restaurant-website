import os
import django
import json
import urllib.request
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mrsix.settings')
django.setup()

from core.models import MenuItem

def fetch_wiki_image(article_title):
    api_url = f"https://en.wikipedia.org/w/api.php?action=query&titles={article_title}&prop=pageimages&format=json&pithumbsize=1024"
    req = urllib.request.Request(api_url, headers={'User-Agent': 'Mozilla/5.0 MrSixApp/1.0'})
    try:
        response = urllib.request.urlopen(req, timeout=15)
        data = json.loads(response.read().decode('utf-8'))
        pages = data['query']['pages']
        for page_id in pages:
            if 'thumbnail' in pages[page_id]:
                img_url = pages[page_id]['thumbnail']['source']
                print(f"Found image URL for {article_title}: {img_url}")
                img_req = urllib.request.Request(img_url, headers={'User-Agent': 'Mozilla/5.0 MrSixApp/1.0'})
                img_response = urllib.request.urlopen(img_req, timeout=15)
                return ContentFile(img_response.read())
    except Exception as e:
        print(f"Failed to fetch Wiki image for {article_title}: {e}")
    return None

def main():
    mappings = {
        "Truffle Fries": "French_fries",
        "Caesar Salad": "Caesar_salad",
        "Bruschetta": "Bruschetta"
    }
    
    for item_name, wiki_title in mappings.items():
        try:
            item = MenuItem.objects.filter(name=item_name).first()
            if item:
                print(f"Fetching {item_name} from Wikipedia ({wiki_title})...")
                img_content = fetch_wiki_image(wiki_title)
                if img_content:
                    item.image.save(f"{item_name.replace(' ', '_').lower()}.jpg", img_content)
                    item.save()
                    print(f"Successfully updated image for {item.name}")
            else:
                print(f"Item not found: {item_name}")
        except Exception as e:
            print(f"Error updating {item_name}: {e}")

if __name__ == '__main__':
    main()
