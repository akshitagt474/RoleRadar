import os
import asyncio  # ✅ Fix: Import asyncio to safely run sync code in async context
from firecrawl import Firecrawl
from dotenv import load_dotenv

load_dotenv()

class ScraperService:
    def __init__(self):
        self.app = Firecrawl(api_key=os.getenv("FIRECRAWL_API_KEY"))

    async def get_page_markdown(self, url: str) -> str:
        try:
            # ✅ Fix: Wrap sync scrape() in asyncio.to_thread so it doesn't block the event loop
            result = await asyncio.to_thread(self.app.scrape, url, formats=['markdown'])

            # ✅ Fix: Firecrawl SDK returns an object with a .markdown attribute directly
            return result.markdown or ""

        except Exception as e:
            print(f"Firecrawl Error Details: {str(e)}")
            raise Exception(f"Scraper failed: {str(e)}")