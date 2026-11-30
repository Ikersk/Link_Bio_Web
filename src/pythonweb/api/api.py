from fastapi import FastAPI
import pythonweb.constants as const
from pythonweb.models.github_status import GithubActivity
from .github_api import GithubAPI
# API

fastapi_app = FastAPI()
GITHUB_API = GithubAPI()

@fastapi_app.get("/hello")
async def hello() -> str:
    return "Hello, World!"

@fastapi_app.get("/repo")
async def repo() -> str:
    return const.REPO

@fastapi_app.get("/github-status/{user}", response_model=GithubActivity)
async def get_github_status(user: str):
    return await GITHUB_API.get_activity(user)