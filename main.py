from fastapi import FastAPI, Request
from trigger import process_checklist

app = FastAPI()

@app.post("/webhook")
async def notion_webhook(req: Request):
    try:
        body = await req.json()
    except:
        return {"status": "invalid"}

    print("Parsed:", body)

    # ignore verification
    if "verification_token" in body:
        return {"status": "verified"}

    # only react to page updates
    if body.get("type") != "page.content_updated":
        return {"status": "ignored"}

    page_id = body.get("entity", {}).get("id")

    if not page_id:
        return {"status": "no page"}

    # 🔥 trigger your logic
    process_checklist(page_id)

    return {"status": "triggered"}