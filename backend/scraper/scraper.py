import time
import sys
from parser import HackerNewsParser
from db import Database

def main():
    print("Starting Hacker News scraper...")

    parser = HackerNewsParser()
    db = Database()

    try:
        articles = parser.scrape_frontpage()
        print(f"Found {len(articles)} articles")

        for article in articles:
            db.insert_or_update_article(article)
            print(f"Processed: {article['title'][:50]}...")

        print("Scraping completed successfully")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    finally:
        db.close()

if __name__ == "__main__":
    main()
