import sys
import asyncio
from pprint import pprint
from crawl import get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, crawl_site_async
from json_report import write_json_report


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
    page_data = await crawl_site_async(base_url, max_concurrency, max_pages)
    write_json_report(page_data)
    
        



if __name__ == "__main__":
    asyncio.run(main())
