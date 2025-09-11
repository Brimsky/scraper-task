import os
import sys
import logging
import time
from datetime import datetime
from typing import Dict, List, Set

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from parser import HackerNewsParser
from db import Database

def setup_logging() -> logging.Logger:
    os.makedirs('logs', exist_ok=True)
    
    logger = logging.getLogger('hackernews_scraper')
    logger.setLevel(logging.INFO)
    
    logger.handlers.clear()
    
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)
    
    file_handler = logging.FileHandler('logs/scraper.log')
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
    )
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)
    
    return logger

def validate_environment() -> bool:
    required_vars = ['DB_HOST', 'DB_PORT', 'DB_DATABASE', 'DB_USERNAME', 'DB_PASSWORD']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print(f"Error: Missing required environment variables: {', '.join(missing_vars)}")
        return False
    
    return True

def main():
    logger = setup_logging()
    
    logger.info("=" * 60)
    logger.info("Hacker News Scraper Starting")
    logger.info("=" * 60)
    
    if not validate_environment():
        logger.error("Environment validation failed")
        sys.exit(1)
    
    parser = None
    db = None
    stats = {
        'start_time': datetime.now(),
        'articles_found': 0,
        'articles_processed': 0,
        'articles_skipped': 0,
        'articles_errors': 0,
        'deleted_articles_count': 0
    }
    
    try:
        logger.info("Connecting to database...")
        db = Database()
        
        if not db.test_connection():
            logger.error("Database connection test failed")
            sys.exit(1)
        
        logger.info("Fetching deleted articles...")
        deleted_articles = db.get_deleted_articles()
        stats['deleted_articles_count'] = len(deleted_articles)
        logger.info(f"Found {len(deleted_articles)} deleted articles to skip")
        
        logger.info("Initializing Hacker News parser...")
        parser = HackerNewsParser()
        
        logger.info("Starting to scrape Hacker News frontpage...")
        articles = parser.scrape_frontpage()
        stats['articles_found'] = len(articles)
        logger.info(f"Found {len(articles)} articles to process")
        
        for i, article in enumerate(articles, 1):
            try:
                if article['hn_id'] in deleted_articles:
                    stats['articles_skipped'] += 1
                    logger.debug(f"Skipping deleted article: {article['hn_id']}")
                    continue
                
                success = db.insert_or_update_article(article)
                if success:
                    stats['articles_processed'] += 1
                    logger.debug(f"Processed article {i}/{len(articles)}: {article['title'][:50]}...")
                else:
                    stats['articles_errors'] += 1
                    logger.warning(f"Failed to process article: {article['hn_id']}")
                
                if i % 10 == 0:
                    time.sleep(0.5)
                    
            except Exception as e:
                stats['articles_errors'] += 1
                logger.error(f"Error processing article {article.get('hn_id', 'unknown')}: {e}")
                continue
        
        stats['end_time'] = datetime.now()
        stats['duration'] = stats['end_time'] - stats['start_time']
        logger.info("=" * 60)
        logger.info("SCRAPING COMPLETED")
        logger.info("=" * 60)
        logger.info(f"Duration: {stats['duration']}")
        logger.info(f"Articles found: {stats['articles_found']}")
        logger.info(f"Articles processed: {stats['articles_processed']}")
        logger.info(f"Articles skipped (deleted): {stats['articles_skipped']}")
        logger.info(f"Articles with errors: {stats['articles_errors']}")
        logger.info(f"Deleted articles in DB: {stats['deleted_articles_count']}")
        logger.info("=" * 60)
        
        if stats['articles_errors'] > 0:
            logger.warning(f"Completed with {stats['articles_errors']} errors")
            sys.exit(1)
        else:
            logger.info("Scraping completed successfully")
            sys.exit(0)
            
    except KeyboardInterrupt:
        logger.warning("Scraping interrupted by user")
        sys.exit(130)
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        sys.exit(1)
    finally:
        if db:
            try:
                db.close()
            except Exception as e:
                logger.error(f"Error closing database: {e}")

if __name__ == "__main__":
    main()
