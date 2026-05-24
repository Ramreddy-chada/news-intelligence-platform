import os
import json
import requests
from datetime import datetime

def fetch_and_store_news():
    print("Starting news ingestion process...")
    
    # Free public feed for tech news headlines
    url = "https://api.rss2json.com/v1/api.json?rss_url=https://news.ycombinator.com/rss"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status() 
        data = response.json()
        
        # 1. Define the folder path cleanly
        folder_path = os.path.join("storage", "raw-news-data-lake")
        
        # 2. FIXED: Automatically create the folders if Windows can't find them
        os.makedirs(folder_path, exist_ok=True)
        
        # 3. Create the unique filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(folder_path, f"news_{timestamp}.json")
        
        # Save the raw JSON data
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            
        print(f"Successfully ingested {len(data.get('items', []))} articles!")
        print(f"Raw data saved to: {filename}")
        return filename

    except Exception as e:
        print(f"Error during ingestion: {e}")
        return None

if __name__ == "__main__":
    fetch_and_store_news()