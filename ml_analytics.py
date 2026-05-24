import os
import sqlite3
import json
import glob
import math

def calculate_rolling_momentum():
    print("🧠 Starting AI & Predictive ML Analytics Engine...")
    
    db_path = "news_analytics.db"
    if not os.path.exists(db_path):
        print("❌ Error: news_analytics.db not found! Run load_to_database.py first.")
        return
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 1. Fetch raw time-series metrics from our SQL engine
    cursor.execute("SELECT id, title, sentiment_score, entities FROM tech_news_metrics ORDER BY id ASC")
    rows = cursor.fetchall()
    
    if len(rows) < 3:
        print("⚠️ Not enough data points to calculate ML trajectory. Processing another batch first...")
        return

    print(f"📈 Extracting {len(rows)} data points for statistical feature building...")
    
    scores = [row[2] for row in rows]
    
    # 2. FEATURE ENGINEERING: Calculate a 3-point weighted moving average (WMA)
    # This acts as our localized smoothing function to track trend momentum
    smoothed_trends = []
    for i in range(len(scores)):
        if i < 2:
            smoothed_trends.append(scores[i]) # Fallback for initial data points
        else:
            # Giving 50% weight to current news, 30% to yesterday, 20% to day before
            wma = (scores[i] * 0.5) + (scores[i-1] * 0.3) + (scores[i-2] * 0.2)
            smoothed_trends.append(wma)
            
    # 3. ALGORITHMIC PREDICTION: Simple Linear Regression Implementation
    # Calculating slope (m) and intercept (c) for y = mx + c to predict the next trend point
    n = len(scores)
    x = list(range(n)) # Time steps
    y = smoothed_trends
    
    sum_x = sum(x)
    sum_y = sum(y)
    sum_x_squared = sum([xi**2 for xi in x])
    sum_xy = sum([xi*yi for xi, yi in zip(x, y)])
    
    # Calculate Slope (m)
    denominator = (n * sum_x_squared) - (sum_x ** 2)
    if denominator == 0:
        slope = 0
    else:
        slope = ((n * sum_xy) - (sum_x * sum_y)) / denominator
        
    # Calculate Intercept (c)
    intercept = (sum_y - (slope * sum_x)) / n
    
    # Predict the NEXT data point (step 'n')
    predicted_next_sentiment = (slope * n) + intercept
    # Clamp results strictly between -1.0 and 1.0 boundary metrics
    predicted_next_sentiment = max(-1.0, min(1.0, predicted_next_sentiment))
    
    # 4. REPORT GENERATION
    print("\n================ PREDICTIVE ML ENGINE REPORT ================")
    print(f"Current Cumulative Sentiment Vector: {scores[-1]:+.2f}")
    print(f"Calculated Momentum Vector (Slope):  {slope:+.4f}")
    
    print("\n🔮 MARKET TRAJECTORY FORECAST:")
    if slope > 0.05:
        print("🟢 TRAJECTORY: BULLISH ECOSYSTEM EXPANSION")
        print("   Implication: Positive technological releases dominate. Excellent time for deployment windows.")
    elif slope < -0.05:
        print("🔴 TRAJECTORY: BEARISH ECOSYSTEM RISK")
        print("   Implication: Critical infrastructure exposures or security breaches are altering market confidence.")
    else:
        print("🟡 TRAJECTORY: HORIZONTAL MARKET STABILIZATION")
        print("   Implication: Market sentiment is neutral and tightly balanced.")
        
    print(f"\nTarget Horizon Sentiment Prediction: {predicted_next_sentiment:+.2f}")
    print("=============================================================")
    
    conn.close()

if __name__ == "__main__":
    calculate_rolling_momentum()