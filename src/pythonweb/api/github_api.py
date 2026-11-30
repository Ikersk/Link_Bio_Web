import os
from datetime import datetime, timezone
import dotenv
import httpx
from pythonweb.models.github_status import GithubActivity

class GithubAPI:

    dotenv.load_dotenv()
    TOKEN = os.environ.get("GITHUB_TOKEN")

    async def get_activity(self, user: str = "Ikersk") -> GithubActivity:
        headers = {"Accept": "application/vnd.github.v3+json"}
        if self.TOKEN:
            headers["Authorization"] = f"Bearer {self.TOKEN}"

        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                f"https://api.github.com/users/{user}/events/public",
                headers=headers,
            )
        response.raise_for_status()

        events = response.json()
        is_active = False
        if events:
            latest_event = events[0]
            created_str = latest_event["created_at"].replace("Z", "+00:00")
            event_time = datetime.fromisoformat(created_str)
            seconds_ago = (datetime.now(timezone.utc) - event_time).total_seconds()
            is_active = 0 <= seconds_ago < 24 * 60 * 60

        return GithubActivity(
            is_active=is_active,
            label="Activo en GitHub" if is_active else "No activo en GitHub",
            repo_url=f"https://github.com/{user}",
        )