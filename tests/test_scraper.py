from scraper.scraper import Scraper


def test_parse_relative_link():
    html = "<html><body><a href=\"/path\">Hello</a></body></html>"
    s = Scraper()
    items = s.parse(html, "a", base_url="https://example.com")
    assert items == [{"text": "Hello", "href": "https://example.com/path"}]
