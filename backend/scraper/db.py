import psycopg2
import psycopg2.extras
import os
import logging
from typing import Dict, List, Set, Optional
from datetime import datetime

class Database:
    def __init__(self):
        self.connection = None
        self.cursor = None
        self.logger = logging.getLogger(__name__)
        
        try:
            self.connection = psycopg2.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                port=os.getenv('DB_PORT', '5432'),
                database=os.getenv('DB_DATABASE'),
                user=os.getenv('DB_USERNAME'),
                password=os.getenv('DB_PASSWORD'),
                connect_timeout=10
            )
            self.cursor = self.connection.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
            self.logger.info("Database connection established successfully")
        except psycopg2.Error as e:
            self.logger.error(f"Failed to connect to database: {e}")
            raise

    def get_deleted_articles(self) -> Set[str]:
        try:
            query = "SELECT hn_id FROM articles WHERE is_deleted = true"
            self.cursor.execute(query)
            result = self.cursor.fetchall()
            deleted_ids = {row['hn_id'] for row in result}
            self.logger.info(f"Found {len(deleted_ids)} deleted articles")
            return deleted_ids
        except psycopg2.Error as e:
            self.logger.error(f"Error fetching deleted articles: {e}")
            return set()

    def insert_or_update_article(self, article: Dict) -> bool:
        try:
            query = """
            INSERT INTO articles (title, link, points, hn_created_at, hn_id, created_at, updated_at)
            VALUES (%s, %s, %s, %s, %s, NOW(), NOW())
            ON CONFLICT (hn_id) 
            DO UPDATE SET 
                points = EXCLUDED.points,
                updated_at = NOW()
            WHERE articles.is_deleted = false
            """
            
            self.cursor.execute(query, (
                article['title'],
                article['link'],
                article['points'],
                article['hn_created_at'],
                article['hn_id']
            ))
            self.connection.commit()
            return True
            
        except psycopg2.Error as e:
            self.logger.error(f"Error inserting/updating article {article.get('hn_id', 'unknown')}: {e}")
            self.connection.rollback()
            return False

    def test_connection(self) -> bool:
        try:
            self.cursor.execute("SELECT 1")
            result = self.cursor.fetchone()
            return result is not None
        except psycopg2.Error as e:
            self.logger.error(f"Database connection test failed: {e}")
            return False

    def close(self):
        try:
            if self.cursor:
                self.cursor.close()
            if self.connection:
                self.connection.close()
            self.logger.info("Database connection closed")
        except psycopg2.Error as e:
            self.logger.error(f"Error closing database connection: {e}")
