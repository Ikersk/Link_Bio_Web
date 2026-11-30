import reflex as rx
from pythonweb.api.api import get_github_status
from pythonweb.models.github_status import GithubActivity

USER = "Ikersk"


class PageState(rx.State):
    github_status: GithubActivity = GithubActivity(
        is_active=False,
        label="No activo en GitHub",
    )

    @rx.event
    async def check_github(self):
        self.github_status = await get_github_status(USER)