from grizlly_cli.utilities.ApiHandler import grizzly_api_key
from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

@app.post("/webhook/{token}")
async def webhook(token: str, request: Request):
    if token != grizzly_api_key:
        raise HTTPException(404)
    data = await request.json()
    return data