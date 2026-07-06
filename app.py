from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
async def home():
    return {"status": "running"}

@app.post("/monday")
async def monday_webhook(request: Request):
    data = await request.json()

    print("=" * 50)
    print("Webhook received!")
    print(data)
    print("=" * 50)

    return {"status": "received"}