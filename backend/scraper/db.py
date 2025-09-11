import psycopg2
import os
from typing import Dict, List

class Database:
    def __init__(self):
        self.connection = psycopg2.connect(
            host=os.getenv('DB_HOST'),
            port=os.getenv('DB_PORT'),
            database=os.getenv('DB_DATABASE'),
            user=os.getenv('DB_USERNAME'),
            password=os.getenv('DB_PASSWORD')
        )
        self.cursor = self.connection.cursor()

    def insert_or_update_article(self, article: Dict):
        query = """
        INSERT INTO articles (title, link, points, hn_created_at, hn_id)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (hn_id)
        DO UPDATE SET
            points = EXCLUDED.points,
            updated_at = CURRENT_TIMESTAMP
        WHERE articles.is_deleted = false
        """
        self.cursor.execute(query, (
            article['title'],
            article['link'],
            article['points'],
            article['created_at'],
            article['hn_id']
        ))
        self.connection.commit()

    def close(self):
        self.cursor.close()
        self.connection.close()
