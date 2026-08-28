from urllib.parse import urlsplit
from bs4 import BeautifulSoup, Tag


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


