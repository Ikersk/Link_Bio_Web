from fastapi import FastAPI
import asyncio

# API

fastapi_app = FastAPI()

@fastapi_app.get("/hello")
async def hello() -> str:
    return "Hello, World!"