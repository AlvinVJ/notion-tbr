from notion_service import get_unchecked_items, check_item
import urllib.parse

def is_url(text):
    try:
        result = urllib.parse.urlparse(text)
        return all([result.scheme, result.netloc])
    except ValueError:
        return False

def process_checklist(page_id):
    print("Triggered for page:", page_id)

    items = get_unchecked_items(page_id)

    print("\n--- Unchecked items ---")
    for item in items:
        text = item["text"]
        print(text)
        
        if not is_url(text.strip()):
            print(f"Checking off non-link item: {text}")
            check_item(item["id"])