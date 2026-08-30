import sys
from crawl import get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, get_html, crawl_page
from pprint import pprint


def main():
    if len(sys.argv) < 2:
        print("no website provided")
        exit(1)
    elif len(sys.argv) > 2:
        print("too many arguments provided")
        exit(1)
    print(f"starting crawl of: {sys.argv[1]}")

    result = crawl_page(sys.argv[1])
    print(f"Number of pages visited: {len([key for key in result])}\n")
    for key in result:
        print(f"Value for site {key}: {result[key]}\n")
        



if __name__ == "__main__":
    main()
