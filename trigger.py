from notion_service import get_unchecked_items

def process_checklist(page_id):
    print("Triggered for page:", page_id)

    items = get_unchecked_items(page_id)

    print("\n--- Unchecked items ---")
    for item in items:
        print(item)