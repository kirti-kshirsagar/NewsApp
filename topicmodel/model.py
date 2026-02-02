from config import NUM_TOPICS, TFIDF_MAX_FEATURES, RANDOM_SEED
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import numpy as np
from utils.exceptions import TopicModelError

class TopicModel:
    def __init__(self):
        # Load config values directly
        self.num_topics = NUM_TOPICS
        self.vectorizer = TfidfVectorizer(
            max_features=TFIDF_MAX_FEATURES,
            stop_words="english"
        )
        self.model = KMeans(
            n_clusters=self.num_topics,
            random_state=RANDOM_SEED,
            n_init="auto"
        )
        self.is_fitted = False

    def fit_predict(self, documents):
        """
        Fit the vectorizer+clustering on the text and return cluster assignments.
        """
        try:
            tfidf_matrix = self.vectorizer.fit_transform(documents)
            clusters = self.model.fit_predict(tfidf_matrix)
            self.is_fitted = True
            return clusters
        except Exception as exc:
            raise TopicModelError("Error running clustering") from exc

    def extract_keywords(self, top_n):
        """
        Return list of top N keywords for each cluster based on cluster centers.
        """
        if not self.is_fitted:
            raise TopicModelError("Model not fitted yet")

        try:
            terms = np.array(self.vectorizer.get_feature_names_out())
            keywords_per_topic = []
            for idx in range(self.num_topics):
                # pick top-n features from cluster center
                center = self.model.cluster_centers_[idx]
                top_indices = center.argsort()[-top_n:][::-1]
                keywords_per_topic.append(list(terms[top_indices]))
            return keywords_per_topic

        except Exception as exc:
            raise TopicModelError("Error extracting keywords") from exc

    # Alias for compatibility
    def get_topic_keywords(self, top_n):
        """
        Alias for extract_keywords so app code can call consistently.
        """
        return self.extract_keywords(top_n)
