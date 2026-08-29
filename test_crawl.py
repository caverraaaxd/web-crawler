import unittest
from crawl import normalize_url, get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, get_images_from_html, extract_page_data


class TestNormalizeUrl(unittest.TestCase):
    """URL normalization: scheme stripping, lowercasing and trailing slashes."""

    def test_normalize_url(self) -> None:
        input_url = "https://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_capitals(self) -> None:
        input_url = "https://CRAWLER-TEST.com/path"
        actual = normalize_url(input_url)
        expected = "crawler-test.com/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_extra_slash(self) -> None:
        input_url = "https://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_http(self) -> None:
        input_url = "http://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual,expected)

    def test_normalize_url_extra_slash_http(self) -> None:
        input_url = "http://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)


class TestContentExtracting(unittest.TestCase):
    """Content extraction: page headings and the first paragraph."""

    def test_heading(self) -> None:
        html = "<html><body><main><h1>Actual heading</h1><p>There is no heading</p></main></body></html>"
        actual = get_heading_from_html(html)
        expected = "Actual heading"
        self.assertEqual(actual, expected)

    def test_h2_heading(self) -> None:
        html = "<html><body><main><h2>Second heading</h2><p>There is no heading</p></main></body></html>"
        actual = get_heading_from_html(html)
        expected = "Second heading"
        self.assertEqual(actual, expected)

    def test_no_heading(self) -> None:
        html = "<html><body><main><p>There is no heading</p></main></body></html>"
        actual = get_heading_from_html(html)
        expected = ""
        self.assertEqual(actual, expected)

    def test_heading_with_h2(self) -> None:
        html = "<html><body><main><h1>Actual heading</h1><h2>Second heading</h2><p>There is no heading</p></main></body></html>"
        actual = get_heading_from_html(html)
        expected = "Actual heading"
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_main_priority(self) -> None:
        input_body = """<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph.</p>
            </main>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)


    def test_get_first_paragraph_from_html_no_main(self) -> None:
        input_body = """<html><body>
            <p>Outside paragraph.</p>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Outside paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_main_no_p(self) -> None:
        input_body = """<html><body>
            <p>Outside paragraph.</p>
            <main>
            </main>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Outside paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_p(self) -> None:
        input_body = """<html><body>
                <main>
                </main>
            </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)


class TestGettingLinks(unittest.TestCase):
    """Link collection from anchors, both absolute and relative hrefs."""

    def test_get_url_from_html_absolute(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="https://crawler-test.com"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = """<html><body><a href="https://crawler-test.com"><span>Boot.dev</span></a></body></html>
                        <html><body><a href="https://crawler-test.com/main"><span>Boot.dev</span></a></body></html>
                        <html><body><a href="https://crawler-test.com/docs"><span>Boot.dev</span></a></body></html>"""
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com", "https://crawler-test.com/main", "https://crawler-test.com/docs"]
        self.assertEqual(actual, expected)

    def test_get_url_from_html_relative(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="/main"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/main"]
        self.assertEqual(actual, expected)

    def test_get_url_from_html_absolute_and_relative(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = """<html><body><a href="https://crawler-test.com"><span>Boot.dev</span></a></body></html>
                        <html><body><a href="/main"><span>Boot.dev</span></a></body></html>
                        <html><body><a href="https://crawler-test.com/docs"><span>Boot.dev</span></a></body></html>"""
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com", "https://crawler-test.com/main", "https://crawler-test.com/docs"]
        self.assertEqual(actual, expected)


class TestGettingImages(unittest.TestCase):
    """Image source collection from img tags, both absolute and relative srcs."""

    def test_get_images_from_html_relative(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_absolute(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="https://crawler-test.com/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)
        
    def test_get_images_from_html_relative_no_attr(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="/logo.png"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_relative_multiple(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="/logo.png" alt="Logo"><img src="/cat.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png", "https://crawler-test.com/cat.png"]
        self.assertEqual(actual, expected)


class TestPageDataStructuring(unittest.TestCase):
    """Assembling a page's extracted content into a single PageData dict."""

    def test_extract_page_data_basic(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"],
        }
        self.assertEqual(actual, expected)


    def test_extract_page_data_main_section(self) -> None:
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <nav><p>Navigation paragraph</p></nav>
            <main>
                <h1>Main Title</h1>
                <p>Main paragraph content.</p>
            </main>
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        self.assertEqual(actual["heading"], "Main Title")
        self.assertEqual(actual["first_paragraph"], "Main paragraph content.")

    def test_extract_page_data_no_content(self) -> None:
            input_url = "https://crawler-test.com"
            input_body = """<html><body>
            </body></html>"""
            actual = extract_page_data(input_body, input_url)
            expected = {
                "url": "https://crawler-test.com",
                "heading": "",
                "first_paragraph": "",
                "outgoing_links": [],
                "image_urls": [],
            }
            self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()
