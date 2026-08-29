import sys
from crawl import get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, get_html


def main():
    if len(sys.argv) < 2:
        print("no website provided")
        exit(1)
    elif len(sys.argv) > 2:
        print("too many arguments provided")
        exit(1)
    print(f"starting crawl of: {sys.argv[1]}")

    print(get_html(sys.argv[1]))


if __name__ == "__main__":
    main()
