"""Simple, well-documented scraper class using requests + BeautifulSoup."""
from __future__ import annotations

import logging
from typing import List, Dict, Optional
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from .config import DEFAULT_HEADERS, DEFAULT_RATE, DEFAULT_TIMEOUT
from .utils import polite_sleep

logger = logging.getLogger(__name__)


class Scraper:
    def __init__(self, headers: Optional[dict] = None, rate_limit: float = DEFAULT_RATE, timeout: int = DEFAULT_TIMEOUT):
        self.session = requests.Session()
        self.session.headers.update(headers or DEFAULT_HEADERS.copy())
        self.rate_limit = float(rate_limit)
        self.timeout = int(timeout)

    def fetch(self, url: str) -> Optional[str]:
        try:
            resp = self.session.get(url, timeout=self.timeout)
            resp.raise_for_status()
            polite_sleep(self.rate_limit)
            return resp.text
        except requests.RequestException as e:
            logger.exception("Failed to fetch %s: %s", url, e)
            return None

    def parse(self, html: str, selector: str, base_url: Optional[str] = None) -> List[Dict]:
        soup = BeautifulSoup(html, "lxml")
        nodes = soup.select(selector)
        out = []
        for node in nodes:
            text = node.get_text(strip=True)
            href = node.get("href")
            if href:
                href = urljoin(base_url or "", href)
            out.append({"text": text, "href": href})
        return out

    def scrape(self, url: str, selector: str, max_pages: int = 1, pagination_selector: Optional[str] = None) -> List[Dict]:
        results: List[Dict] = []
        current = url
        for i in range(max_pages):
            html = self.fetch(current)
            if not html:
                break
            results.extend(self.parse(html, selector, base_url=current))

            if not pagination_selector:
                break

            soup = BeautifulSoup(html, "lxml")
            next_el = soup.select_one(pagination_selector)
            if not next_el:
                break
            next_href = next_el.get("href")
            if not next_href:
                break
            current = urljoin(current, next_href)

        return results

    @staticmethod
    def save_csv(items: List[Dict], path: str) -> None:
        from .utils import save_csv as _save
        _save(items, path)
