import reflex as rx
from pythonweb.api.api import featured, get_github_status
from pythonweb.models.featured import Featured
from pythonweb.models.github_status import GithubActivity

USER = "Ikersk"


class PageState(rx.State):
    github_status: GithubActivity = GithubActivity(
        is_active=False,
        label="No activo en GitHub",
    )
    featured_info: list[Featured] = []

    @rx.event
    async def check_github(self):
        self.github_status = await get_github_status(USER)
        
    @rx.event
    async def featured_links(self):
        self.featured_info = await featured()