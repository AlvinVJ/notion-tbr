from fastapi import FastAPI, Request
# from trigger import process_unchecked_links

app = FastAPI()

@app.post("/webhook")
async def notion_webhook(req: Request):
    body = await req.json()
    print("Webhook:", body)

    # verification
    if "verification_token" in body:
        return {"status": "verified"}

    # trigger processing
    # process_unchecked_links()

    return {"status": "triggered"}