import sys
import asyncio
from crawl import get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, crawl_site_async
from pprint import pprint


async def main():
    if len(sys.argv) < 2:
        print("no website provided")
        exit(1)
    elif len(sys.argv) > 2:
        print("too many arguments provided")
        exit(1)
    print(f"starting crawl of: {sys.argv[1]}")

    result = await crawl_site_async(sys.argv[1])
    print(f"Number of pages visited: {len(result)}\n")
    for page in result.values():
        print(page)
        



if __name__ == "__main__":
    asyncio.run(main())
