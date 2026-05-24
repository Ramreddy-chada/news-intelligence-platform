import os
import json
import glob
import sqlite3

def load_data_to_sql():
    print("Initializing SQL Analytics Database...")
    
    # Connect to local SQLite file (mirrors a BigQuery Dataset workspace)
    db_path = "news_analytics.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 1. Create a structured table matching our schema
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tech_news_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            summary TEXT,
            sentiment_score REAL,
            entities TEXT
        )
    """)
    conn.commit()

    # Find the latest enriched AI file
    search_path = os.path.join("storage", "processed-data", "*.json")
    files = glob.glob(search_path)
    
    if not files:
        print("❌ No enriched AI data files found. Run 'python process_news.py' first.")
        return
        
    latest_enriched_file = max(files, key=os.path.getctime)
    print(f"📂 Found latest enriched file: {latest_enriched_file}")
    
    with open(latest_enriched_file, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    articles = data.get("processed_articles", [])
    
    # 2. Insert the records into the database
    inserted_count = 0
    for article in articles:
        # Check if this title already exists to avoid duplication
        cursor.execute("SELECT id FROM tech_news_metrics WHERE title = ?", (article['title'],))
        if cursor.fetchone() is None:
            cursor.execute("""
                INSERT INTO tech_news_metrics (title, summary, sentiment_score, entities)
                VALUES (?, ?, ?, ?)
            """, (
                article['title'],
                article['summary'],
                article['sentiment_score'],
                ", ".join(article['key_entities'])
            ))
            inserted_count += 1
            
    conn.commit()
    print(f"✅ Successfully loaded {inserted_count} new rows into SQL analytics table.")

    # 3. RUN AN ANALYTICS QUERY (This mimics your BigQuery workflow!)
    print("\n📊 Running Executive Dashboard SQL Query...")
    
    # Let's pull the average market sentiment and flag critical negative news
    cursor.execute("""
        SELECT 
            COUNT(*) as total_articles,
            AVG(sentiment_score) as avg_market_sentiment,
            SUM(CASE WHEN sentiment_score < 0 THEN 1 ELSE 0 END) as negative_stories_count
        FROM tech_news_metrics
    """)
    
    stats = cursor.fetchone()
    print("\n======= MARKET METRICS REPORT =======")
    print(f"Total Headlines Analyzed: {stats[0]}")
    print(f"Average Market Sentiment: {stats[1]:.2f} (Scale: -1.0 to 1.0)")
    print(f"Critical Risk/Negative Stories: {stats[2]}")
    print("=====================================")

    conn.close()

if __name__ == "__main__":
    load_data_to_sql()