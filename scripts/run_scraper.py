#!/usr/bin/env python3
"""Simple CLI wrapper for the Scraper class."""
import argparse
from scraper.scraper import Scraper


def main():
    p = argparse.ArgumentParser(description="Run the web scraper and save CSV output")
    p.add_argument("--url", required=True, help="Start URL")
    p.add_argument("--selector", required=True, help="CSS selector for items (e.g. 'article h2 a')")
    p.add_argument("--output", default="data/output.csv", help="Output CSV path")
    p.add_argument("--pages", type=int, default=1, help="Max pages to follow")
    p.add_argument("--pagination", default=None, help="CSS selector for next-page link (e.g. '.next a')")
    p.add_argument("--rate", type=float, default=1.0, help="Seconds between requests")
    args = p.parse_args()

    scraper = Scraper(rate_limit=args.rate)
    items = scraper.scrape(args.url, args.selector, max_pages=args.pages, pagination_selector=args.pagination)
    scraper.save_csv(items, args.output)
    print(f"Saved {len(items)} items to {args.output}")


if __name__ == "__main__":
    main()
