import streamlit as st
import logging

from config import NUM_TOPICS, TOP_N_KEYWORDS
from newloader.loader import NewsLoader
from topicmodel.model import TopicModel
from utils.helpers import generate_topic_name, generate_topic_description
from utils.exceptions import DataLoadError, TopicModelError
from utils.streaming import simulate_streaming_ingestion

# Setup logging
logging.basicConfig(
    filename="logs/app.log",
    level=logging.ERROR,
    format="%(asctime)s %(levelname)s %(message)s"
)

@st.cache_data(show_spinner=True)
def load_data():
    loader = NewsLoader()
    return loader.load()

def main():
    st.title("📰 News Topic Discovery App (with Streaming Simulation)")
    st.markdown("Discover and explore topics from a sampled Common Crawl News dataset. Simulate new article ingestion with one click.")

    # Load articles
    try:
        df = load_data()
        st.success(f"Loaded {len(df)} news articles.")
    except DataLoadError as e:
        st.error(f"Data loading error: {str(e)}")
        return

    # Topic Discovery
    try:
        topic_model = TopicModel()
        num_clusters = min(NUM_TOPICS, max(2, len(df)))  # Defensive
        topic_model.num_topics = num_clusters
        topic_model.model.n_clusters = num_clusters

        clusters = topic_model.fit_predict(df["text"].fillna(""))
        df["topic"] = clusters
        keywords_per_topic = topic_model.get_topic_keywords(top_n=TOP_N_KEYWORDS)

        # Generate topic metadata
        topic_meta = {}
        for idx, keywords in enumerate(keywords_per_topic):
            topic_meta[idx] = {
                "name": generate_topic_name(keywords),
                "desc": generate_topic_description(keywords),
                "keywords": keywords
            }

        df["topic_name"] = df["topic"].map(lambda x: topic_meta[x]["name"])
        df["topic_desc"] = df["topic"].map(lambda x: topic_meta[x]["desc"])
    except TopicModelError as e:
        st.error(f"Topic modeling error: {str(e)}")
        return

    # ---- Simulated Streaming Ingestion ----
    if "df" not in st.session_state:
        st.session_state.df = df
    if "topic_model" not in st.session_state:
        st.session_state.topic_model = topic_model
    if "topic_meta" not in st.session_state:
        st.session_state.topic_meta = topic_meta

    # Button for simulating streaming ingestion
    if st.button("Simulate Ingesting 3 New Articles"):
        st.session_state.df = simulate_streaming_ingestion(st.session_state.df, st.session_state.topic_model, n_new=3)
        st.success(f"3 new articles ingested and topics assigned!")
        # Optionally, you could recompute topic_meta and clusters if you want dynamic topics/clustering.

    st.header("Discovered Topics")
    for idx, topic in st.session_state.topic_meta.items():
        st.subheader(f"Topic {idx+1}: {topic['name']}")
        st.write(topic['desc'])
        st.write(f"**Keywords:** {', '.join(topic['keywords'])}")

        # Show a few articles
        topic_articles = st.session_state.df[st.session_state.df["topic"] == idx].head(5)
        for _, row in topic_articles.iterrows():
            st.markdown(f"- [{row['title']}]({row['url']}) ({row['publisher']}, {row['date']})")
        with st.expander("See more articles"):
            for _, row in st.session_state.df[st.session_state.df["topic"] == idx].head(20).iterrows():
                st.write({
                    "Title": row["title"],
                    "Publisher": row["publisher"],
                    "Date": row["date"],
                    "URL": row["url"]
                })
        st.markdown("---")

    # UI - Article Explorer
    st.header("Explore Articles by Topic")
    topic_options = [f"{idx+1}: {st.session_state.topic_meta[idx]['name']}" for idx in st.session_state.topic_meta]
    topic_selected = st.selectbox("Select a topic to view articles:", topic_options)
    topic_idx = int(topic_selected.split(":")[0]) - 1
    articles = st.session_state.df[st.session_state.df["topic"] == topic_idx]
    st.write(f"{len(articles)} articles in this topic.")
    for _, row in articles.iterrows():
        st.markdown(f"### [{row['title']}]({row['url']})")
        st.write(f"**Publisher:** {row['publisher']} | **Date:** {row['date']} | **Language:** {row['language']}")
        st.write(row['text'][:400] + "..." if len(row['text']) > 400 else row['text'])
        st.markdown("---")

if __name__ == "__main__":
    main()
