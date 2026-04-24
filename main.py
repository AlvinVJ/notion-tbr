from fastapi import FastAPI, Request
# from trigger import process_unchecked_links

app = FastAPI()

@app.post("/webhook")
async def notion_webhook(req: Request):

    raw_body = await req.body()
    print("Raw:", raw_body)

    try:
        body = await req.json()
    except Exception:
        return {"status": "invalid json"}

    print("Parsed:", body)

    if "verification_token" in body:
        return {"status": "verified"}

    # your logic here
    return {"status": "ok"}