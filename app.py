from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import json

app = FastAPI()

@app.get("/")
async def home():
    return {"status": "running"}

@app.post("/monday")
async def monday_webhook(request: Request):
    data = await request.json()

    # Monday webhook verification
    if "challenge" in data:
        return JSONResponse({"challenge": data["challenge"]})

    print("=" * 60)
    print("📩 Monday Webhook Received")
    print(json.dumps(data, indent=2))
    print("=" * 60)

    return {"status": "received"}
