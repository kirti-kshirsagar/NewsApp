import pandas as pd
from datasets import load_dataset
from config import LANGUAGE
from utils.helpers import clean_text

def simulate_streaming_ingestion(existing_df, topic_model, n_new=5):
    """
    Simulates the arrival of new articles and assigns them to topics using the existing model.
    """
    ds = load_dataset("stanford-oval/ccnews", split="train", streaming=True)
    new_articles = []
    i = 0
    for x in ds:
        if x.get("language") == LANGUAGE:
            new_articles.append({
                "title": clean_text(x.get("title", "")),
                "text": clean_text(x.get("plain_text", "")),
                "date": x.get("date_publish", ""),
                "publisher": x.get("site_name", ""),
                "url": x.get("url", ""),
                "language": x.get("language", "")
            })
            i += 1
            if i >= n_new:
                break

    new_df = pd.DataFrame(new_articles)
    # Defensive: Only if there are new articles
    if not new_df.empty:
        # Use the same vectorizer and KMeans model
        tfidf_vecs = topic_model.vectorizer.transform(new_df["text"].fillna(""))
        assigned_topics = topic_model.model.predict(tfidf_vecs)
        new_df["topic"] = assigned_topics
        updated_df = pd.concat([existing_df, new_df], ignore_index=True)
        return updated_df
    else:
        return existing_df  # Nothing to add, return unchanged
