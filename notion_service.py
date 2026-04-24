from notion_client import Client
import os
from dotenv import load_dotenv

load_dotenv()
notion = Client(auth=os.getenv("NOTION_API_KEY"))

DATABASE_ID = os.getenv("DATABASE_ID")

def add_book(title, author, goodreads_url, status="Want to Read"):

    response = notion.pages.create(
        parent = {"database_id": DATABASE_ID},
        properties={
            "Title": {   
                "title": [
                    {"text": {"content": title}}
                ]
            },
            "Author": {
                "rich_text": [
                    {"text": {"content": author}}
                ]
            },
            "Link": {   
                "url": goodreads_url
            }
        }
    )
    print(response)

# test
add_book(
    title="The Great Gatsby",
    author="F. Scott Fitzgerald",
    goodreads_url="https://www.goodreads.com/book/show/4671.The_Great_Gatsby"
)

def get_unchecked_items(page_id):
    blocks = notion.blocks.children.list(block_id=page_id)

    unchecked = []

    for block in blocks["results"]:
        if block["type"] == "to_do":
            todo = block["to_do"]

            if not todo["checked"]:
                text = "".join(
                    t["plain_text"] for t in todo["rich_text"]
                )
                unchecked.append({
                    "id": block["id"],
                    "text": text
                })

    return unchecked

def check_item(block_id):
    notion.blocks.update(
        block_id=block_id,
        to_do={
            "checked": True
        }
    )