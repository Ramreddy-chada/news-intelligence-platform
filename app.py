import os
import sqlite3
import streamlit as st
import pandas as pd

# 1. Page Configuration (Sets browser title and layout)
st.set_page_config(page_title="AI News Intelligence Dashboard", layout="wide")

st.title("🤖 AI News Intelligence & Predictive ML Dashboard")
st.markdown("---")

db_path = "news_analytics.db"

if not os.path.exists(db_path):
    st.error("❌ Database not found! Please run your backend scripts first to populate the data.")
else:
    # 2. Database Fetch Layer
    conn = sqlite3.connect(db_path)
    # Read directly into a powerful Pandas Dataframe
    df = pd.read_sql_query("SELECT id, title, summary, sentiment_score, entities FROM tech_news_metrics ORDER BY id DESC", conn)
    conn.close()

    if df.empty:
        st.warning("The database is currently empty.")
    else:
        # 3. High-Level Metrics Layout (KPI Blocks)
        total_articles = len(df)
        avg_sentiment = df['sentiment_score'].mean()
        risk_stories = len(df[df['sentiment_score'] < 0])

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="Total Headlines Processed", value=total_articles)
        with col2:
            # Color code sentiment indicator
            st.metric(label="Average Market Sentiment", value=f"{avg_sentiment:+.2f}", 
                      delta="Bullish" if avg_sentiment > 0.1 else "Bearish" if avg_sentiment < -0.1 else "Neutral")
        with col3:
            st.metric(label="Critical Risk Exposure Flags", value=risk_stories, 
                      delta=f"{risk_stories} threats" if risk_stories > 0 else "Clear", delta_color="inverse")

        st.markdown("### 📈 Real-Time Sentiment Trend Matrix")
        
        # 4. Interactive Live Charting
        # Reverse dataframe to show chronological order (left to right) for the chart
        chart_df = df.iloc[::-1].reset_index()
        st.line_chart(data=chart_df, x="title", y="sentiment_score", use_container_width=True)

        # 5. Data Exploration & Filtering Panel
        st.markdown("### 🔍 Filter and Search Enriched Dataset")
        search_query = st.text_input("Search key entities, tools, or topics (e.g., Microsoft, Python):", "")
        
        if search_query:
            filtered_df = df[df['entities'].str.contains(search_query, case=False) | df['title'].str.contains(search_query, case=False)]
        else:
            filtered_df = df

        # Display clean data table directly on web UI
        st.dataframe(
            filtered_df[['title', 'summary', 'sentiment_score', 'entities']], 
            use_container_width=True,
            hide_index=True
        )