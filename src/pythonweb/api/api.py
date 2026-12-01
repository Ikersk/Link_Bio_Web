import asyncio
from fastapi import FastAPI
import pythonweb.constants as const
from pythonweb.models.featured import Featured
from pythonweb.models.github_status import GithubActivity
from .github_api import GithubAPI
from .supabase_api import SupabaseAPI

# API

fastapi_app = FastAPI()
GITHUB_API = GithubAPI()
SUPABASE_API = SupabaseAPI()

@fastapi_app.get("/hello")
async def hello() -> str:
    return "Hello, World!"

@fastapi_app.get("/repo")
async def repo() -> str:
    return const.REPO

@fastapi_app.get("/github-status/{user}", response_model=GithubActivity)
async def get_github_status(user: str) -> GithubActivity:
    return await GITHUB_API.get_activity(user)

@fastapi_app.get("/featured", response_model=list[Featured])
async def featured() -> list[Featured]:
    return await asyncio.to_thread(SUPABASE_API.featured)