import os
import sqlite3
import matplotlib.pyplot as plt

def generate_sentiment_chart():
    print("📊 Fetching metrics to build your data dashboard...")
    
    db_path = "news_analytics.db"
    if not os.path.exists(db_path):
        print("❌ Error: news_analytics.db not found! Run load_to_database.py first.")
        return
        
    # 1. Connect to our SQL Database and grab the raw metrics
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, sentiment_score FROM tech_news_metrics ORDER BY id ASC")
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("❌ No data found in the database table yet.")
        return

    # 2. Extract columns for our X and Y axes
    article_ids = [row[0] for row in rows]
    titles = [row[1] for row in rows]
    sentiment_scores = [row[2] for row in rows]

    # Shorten titles so they look clean on the chart labels
    short_titles = [t[:25] + "..." if len(t) > 25 else t for t in titles]

    # 3. Initialize the Matplotlib figure canvas
    plt.figure(figsize=(10, 6))
    
    # Draw a neutral baseline line at 0.0
    plt.axhline(0, color='gray', linestyle='--', linewidth=0.8, label="Neutral Baseline")

    # Plot the raw sentiment scores as individual blue points connected by lines
    plt.plot(article_ids, sentiment_scores, color='#1f77b4', marker='o', linewidth=2, markersize=8, label="Article Sentiment")

    # 4. Highlight the negative market downturn
    # If a score is heavily negative, let's flag it visually
    for i, score in enumerate(sentiment_scores):
        if score < 0:
            plt.scatter(article_ids[i], score, color='red', s=150, zorder=5, label="Risk Flag" if "Risk Flag" not in plt.gca().get_legend_handles_labels()[1] else "")
            plt.annotate("CRITICAL DROP", (article_ids[i], score), textcoords="offset points", xytext=(0, -15), ha='center', color='red', weight='bold', fontsize=9)

    # 5. Add titles, legends, and axis configurations
    plt.title("Tech Ecosystem Sentiment Dashboard", fontsize=14, weight='bold', pad=15)
    plt.xlabel("Articles (Timeline)", fontsize=11, labelpad=10)
    plt.ylabel("Sentiment Score (Scale: -1.0 to 1.0)", fontsize=11, labelpad=10)
    
    # Force the Y-axis limits to match our boundaries perfectly
    plt.ylim(-1.1, 1.1)
    
    # Map our shortened headlines directly onto the X-axis tick locations
    plt.xticks(article_ids, short_titles, rotation=15, ha='right', fontsize=9)
    
    plt.grid(axis='y', linestyle=':', alpha=0.6)
    plt.legend(loc="upper left")
    plt.tight_layout() # Prevents labels from getting cut off at the margins

    # 6. Render and display the visual window
    print("📈 Opening chart window...")
    plt.show()

if __name__ == "__main__":
    generate_sentiment_chart()