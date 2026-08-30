import aiohttp
import asyncio
from urllib.parse import urlsplit, urljoin
from bs4 import BeautifulSoup, Tag
from typing import TypedDict


class PageData(TypedDict):
    url: str
    heading: str
    first_paragraph: str
    outgoing_links: list[str]
    image_urls: list[str]
    
    
def normalize_url(url:str) -> str: 
    parsed_url = urlsplit(url)
    full_path = f"{parsed_url.netloc}{parsed_url.path.rstrip("/")}".lower()
    return full_path


def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    h_tag = soup.find("h1") or soup.find("h2")
    return h_tag.get_text(strip=True) if isinstance(h_tag, Tag) else ""


def get_first_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    m_tag = soup.find("main")
    if not m_tag:
        p_tag = soup.find("p")
        return p_tag.get_text(strip=True) if isinstance(p_tag, Tag) else ""
    if not m_tag.p:
        p_tag = soup.find("p")
        return p_tag.get_text(strip=True) if isinstance(p_tag, Tag) else ""
    p_tag = m_tag.p
    return p_tag.get_text(strip=True) if isinstance(p_tag, Tag) else ""


def get_urls_from_html(html: str, base_url: str) -> list[str]:
    urls = []
    soup = BeautifulSoup(html, 'html.parser')
    for link in soup.find_all('a'):
        if not isinstance(link, Tag):
            continue
        raw_url = link.get('href')
        if isinstance(raw_url, str) and raw_url:
            try:
                url = urljoin(base_url, raw_url)
                urls.append(url)
            except Exception as e:
                print(f"{str(e)}: {url}")
    return urls



def get_images_from_html(html: str, base_url: str) -> list[str]:
    images = []
    soup = BeautifulSoup(html, 'html.parser')
    for image in soup.find_all('img'):
        if not isinstance(image, Tag):
            continue
        raw_image = image.get('src')
        if isinstance(raw_image, str) and raw_image:
            try:
                full_image = urljoin(base_url, raw_image)
                images.append(full_image)
            except Exception as e:
                print(f"{str(e)}: {raw_image}")
    return images

def extract_page_data(html: str, page_url: str) -> PageData:
    return {
        "url": page_url,
        "heading": get_heading_from_html(html),
        "first_paragraph": get_first_paragraph_from_html(html),
        "outgoing_links": get_urls_from_html(html, page_url),
        "image_urls": get_images_from_html(html, page_url)
    }

class AsyncCrawler:
    def __init__(self, base_url) -> None:
        self.base_url = base_url
        self.base_domain = urlsplit(base_url).netloc
        self.page_data: dict[str, PageData] = {}
        self.lock = asyncio.Lock()
        self.max_concurrency = 5
        self.semaphore = asyncio.Semaphore(self.max_concurrency)
        self.session: aiohttp.ClientSession | None = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def add_page_visit(self, normalized_url: str) -> bool:
        async with self.lock:
            if normalized_url not in self.page_data.keys():
                return True
            return False

    async def get_html(self, url: str) -> str | None:
        try:
            async with self.session.get(url, headers={"User-Agent": "BootCrawler/1.0"}) as resp:
                if resp.status >= 400:
                    raise Exception(f"HTTP error: {resp.status}")
                if "text/html" not in resp.headers.get('content-type', ''):
                    raise Exception(f"Content-Type header is not 'text/html'")
                return await resp.text()
        except Exception as e:
            raise Exception(f"Failed to fetch {url}: {e}")
        
    async def crawl_page(self, current_url:str):

        parsed_base_url = urlsplit(self.base_url)
        parsed_current_url = urlsplit(current_url)
        if parsed_base_url.netloc != parsed_current_url.netloc:
            return

        normalized_current_url = normalize_url(current_url)
        if not await self.add_page_visit(normalized_current_url):
            return
        
        async with self.semaphore:
            html = await self.get_html(current_url)
            if html is None:
                return self.page_data
            async with self.lock:
                self.page_data.update({normalized_current_url: extract_page_data(html, normalized_current_url)})
    
        urls = get_urls_from_html(html, self.base_url)
        tasks = []
        for url in urls:
            tasks.append(asyncio.create_task(self.crawl_page(url)))
        if tasks:
            await asyncio.gather(*tasks)
    
    async def crawl(self) -> dict[str, PageData]:
        await self.crawl_page(self.base_url)
        return self.page_data

async def crawl_site_async(base_url:str) -> dict[str, PageData]:
    async with AsyncCrawler(base_url) as crawler:
        return await crawler.crawl()

