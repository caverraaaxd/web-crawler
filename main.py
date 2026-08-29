from crawl import get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html

def main():
    print(get_urls_from_html("""<html><body><a href="https://crawler-test.com"><span>Boot.dev</span></a></body></html>
                    <html><body><a href="/main"><span>Boot.dev</span></a></body></html>
                    <html><body><a href="https://crawler-test.com/docs"><span>Boot.dev</span></a></body></html>""", "https://crawler-test.com"))
   


if __name__ == "__main__":
    main()
