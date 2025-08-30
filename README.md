# Python Web Scraper

Small scraper that extracts text+links using a CSS selector and writes CSV.

## Quickstart

1. Create a virtualenv and activate it.
2. `pip install -r requirements.txt`
3. Run example:

```bash
python scripts/run_scraper.py --url "https://example.com" --selector "article h2 a" --output data/output.csv --pages 1
```

## Notes
- Use `--pagination` to pass a CSS selector for the "next page" link.
- Be polite: set `--rate` to a non-zero number (seconds between requests).
