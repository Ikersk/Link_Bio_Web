import os
import dotenv
from supabase import create_client, Client
from pythonweb.models.featured import Featured


class SupabaseAPI:

    dotenv.load_dotenv()

    SUPABASE_URL = os.environ.get("SUPABASE_URL")
    SUPABASE_PUBLISHABLE_KEY = os.environ.get("SUPABASE_PUBLISHABLE_KEY")

    def __init__(self) -> None:
        if self.SUPABASE_URL != None and self.SUPABASE_PUBLISHABLE_KEY != None:
            self.supabase: Client = create_client(
                self.SUPABASE_URL, self.SUPABASE_PUBLISHABLE_KEY
            )

    def featured(self) -> list[Featured]:

        response = self.supabase.table(
            "Destacado").select("*").order("init_date").limit(4).execute()

        featured_data = []

        if len(response.data) > 0:
            for featured_item in response.data:
                featured_data.append(
                    Featured(
                        title=featured_item["title"],
                        image=featured_item["image"],
                        url=featured_item["url"]
                    )
                )
        print("Featured data:", featured_data)
        return featured_data