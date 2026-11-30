from pydantic import BaseModel 

class GithubActivity(BaseModel):
    is_active: bool = False
    label: str = ""
    repo_url: str = "https://github.com/Ikersk"