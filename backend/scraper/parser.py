import requests
from bs4 import BeautifulSoup
from datetime import datetime
import re

class HackerNewsParser:
    def __init__(self):
        self.base_url = "https://news.ycombinator.com"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def scrape_frontpage(self):
        response = self.session.get(self.base_url)
        soup = BeautifulSoup(response.content, 'html.parser')

        articles = []
        rows = soup.select('.athing')

        for row in rows:
            hn_id = row.get('id')
            title_elem = row.select_one('.titleline > a')

            if not title_elem:
                continue

            title = title_elem.get_text().strip()
            link = title_elem.get('href', '')

            # Make relative links absolute
            if link.startswith('item?id='):
                link = f"{self.base_url}/{link}"

            # Get points and date from next sibling
            meta_row = row.find_next_sibling('tr')
            if meta_row:
                score_elem = meta_row.select_one('.score')
                points = 0
                if score_elem:
                    points = int(re.findall(r'\d+', score_elem.get_text())[0])

                age_elem = meta_row.select_one('.age')
                created_at = datetime.now()  # Simplified - could parse actual time

            articles.append({
                'hn_id': hn_id,
                'title': title,
                'link': link,
                'points': points,
                'created_at': created_at
            })

        return articles
