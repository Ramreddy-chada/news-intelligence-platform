import os
import json
import glob
from google import genai
from pydantic import BaseModel, Field

# Define the data schema structures natively
class ArticleAnalysis(BaseModel):
    title: str = Field(description="The original headline of the article")
    summary: str = Field(description="A crisp, 1-sentence summary of what this article implies for the tech industry.")
    sentiment_score: float = Field(description="Sentiment score between -1.0 and 1.0.")
    key_entities: list[str] = Field(description="List of company names or tools mentioned.")

class NewsBatchReport(BaseModel):
    processed_articles: list[ArticleAnalysis]

def process_latest_news():
    # HARDCODING THE KEY: Direct client injection ensures Windows can't hide it
    # Replace the text inside the quotes with your live fresh key string (AIzaSy...)
    client = genai.Client(api_key="AIzaSyDwMTIMbXM2RWk5rG1LajPA1pE8bJQv4ng")
    
    search_path = os.path.join("storage", "raw-news-data-lake", "*.json")
    files = glob.glob(search_path)
    
    if not files:
        print("❌ No raw news files found. Please run 'python ingest_news.py' first.")
        return
        
    latest_file = max(files, key=os.path.getctime)
    print(f"📂 Found latest raw file: {latest_file}")
    
    with open(latest_file, "r", encoding="utf-8") as f:
        news_data = json.load(f)
        
    articles = news_data.get("items", [])[:5]
    if not articles:
        print("❌ No articles found inside the JSON file.")
        return

    headlines = [item.get("title") for item in articles]
    print(f"Analyzing {len(headlines)} headlines with Gemini...")

    prompt = f"Analyze these headlines and map them to our schema:\n{json.dumps(headlines, indent=2)}"

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_schema": NewsBatchReport
            }
        )
        
        enriched_data = json.loads(response.text)
        
        output_folder = os.path.join("storage", "processed-data")
        os.makedirs(output_folder, exist_ok=True)
        output_filename = os.path.join(output_folder, f"enriched_{os.path.basename(latest_file)}")
        
        with open(output_filename, "w", encoding="utf-8") as f:
            json.dump(enriched_data, f, indent=4, ensure_ascii=False)
            
        print("✨ AI Processing Complete!")
        print(f"💾 Structured analysis saved to: {output_filename}")
        
        print("\n--- Quick Analytics Preview ---")
        for article in enriched_data.get("processed_articles", []):
            print(f"\n📰 Title: {article['title']}")
            print(f"🤖 Summary: {article['summary']}")
            print(f"📊 Sentiment: {article['sentiment_score']} | Entities: {', '.join(article['key_entities'])}")

    except Exception as e:
        print(f"❌ Error during AI processing: {e}")

if __name__ == "__main__":
    process_latest_news()