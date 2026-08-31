import sys
import asyncio
from crawl import get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, crawl_site_async
from pprint import pprint


async def main():
    if len(sys.argv) < 2:
        print("no website provided")
        exit(1)
    elif len(sys.argv) < 3:
        print("no max_concurrency provided")
        exit(1)
    if len(sys.argv) < 4:
        print("no max_pages provided")
        exit(1)
    elif len(sys.argv) > 4:
        print("too many arguments provided")
        exit(1)
    print(f"starting crawl of: {sys.argv[1]}")

    base_url = sys.argv[1]
    max_concurrency = int(sys.argv[2])
    max_pages = int(sys.argv[3])
    result = await crawl_site_async(base_url, max_concurrency, max_pages)
    print(f"Number of pages visited: {len(result)}\n")
    for page in result.values():
        print(page)
        



if __name__ == "__main__":
    asyncio.run(main())
