import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import re
import logging
import time
from urllib.parse import urljoin, urlparse
from typing import List, Dict, Optional

class HackerNewsParser:
    def __init__(self):
        self.base_url = "https://news.ycombinator.com"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        self.logger = logging.getLogger(__name__)

    def scrape_frontpage(self) -> List[Dict]:
        try:
            self.logger.info("Starting to scrape Hacker News frontpage")
            response = self.session.get(self.base_url, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            articles = []
            rows = soup.select('.athing')

            self.logger.info(f"Found {len(rows)} article rows to process")

            for i, row in enumerate(rows):
                try:
                    article = self._parse_article_row(row)
                    if article:
                        articles.append(article)
                        self.logger.debug(f"Parsed article {i+1}: {article['title'][:50]}...")
                    
                    if i > 0 and i % 10 == 0:
                        time.sleep(1)
                        
                except Exception as e:
                    self.logger.warning(f"Error parsing article row {i+1}: {e}")
                    continue

            self.logger.info(f"Successfully parsed {len(articles)} articles")
            return articles

        except requests.RequestException as e:
            self.logger.error(f"Network error while scraping: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected error while scraping: {e}")
            raise

    def _parse_article_row(self, row) -> Optional[Dict]:
        try:
            hn_id = row.get('id')
            if not hn_id:
                return None

            title_elem = row.select_one('.titleline > a')
            if not title_elem:
                return None

            title = title_elem.get_text().strip()
            link = title_elem.get('href', '')

            if link.startswith('item?id='):
                link = f"{self.base_url}/{link}"
            elif link.startswith('/'):
                link = urljoin(self.base_url, link)
            elif not link.startswith(('http://', 'https://')):
                link = f"https://{link}"

            meta_row = row.find_next_sibling('tr')
            points = 0
            hn_created_at = datetime.now()

            if meta_row:
                score_elem = meta_row.select_one('.score')
                if score_elem:
                    points_text = score_elem.get_text()
                    points_match = re.search(r'(\d+)', points_text)
                    if points_match:
                        points = int(points_match.group(1))

                age_elem = meta_row.select_one('.age')
                if age_elem:
                    age_text = age_elem.get('title', '')
                    if age_text:
                        try:
                            hn_created_at = datetime.fromisoformat(age_text.replace('Z', '+00:00'))
                        except ValueError:
                            hn_created_at = self._parse_age_text(age_elem.get_text())

            return {
                'hn_id': hn_id,
                'title': title,
                'link': link,
                'points': points,
                'hn_created_at': hn_created_at
            }

        except Exception as e:
            self.logger.warning(f"Error parsing article row: {e}")
            return None

    def _parse_age_text(self, age_text: str) -> datetime:
        now = datetime.now()
        
        patterns = [
            (r'(\d+)\s+minute[s]?\s+ago', lambda m: now - timedelta(minutes=int(m.group(1)))),
            (r'(\d+)\s+hour[s]?\s+ago', lambda m: now - timedelta(hours=int(m.group(1)))),
            (r'(\d+)\s+day[s]?\s+ago', lambda m: now - timedelta(days=int(m.group(1)))),
            (r'(\d+)\s+week[s]?\s+ago', lambda m: now - timedelta(weeks=int(m.group(1)))),
            (r'(\d+)\s+month[s]?\s+ago', lambda m: now - timedelta(days=int(m.group(1)) * 30)),
            (r'(\d+)\s+year[s]?\s+ago', lambda m: now - timedelta(days=int(m.group(1)) * 365)),
        ]

        for pattern, func in patterns:
            match = re.search(pattern, age_text.lower())
            if match:
                return func(match)

        self.logger.warning(f"Could not parse age text: {age_text}")
        return now
