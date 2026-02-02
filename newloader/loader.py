from datasets import load_dataset
from config import NUM_ARTICLES, LANGUAGE
from utils.helpers import clean_text
from utils.exceptions import DataLoadError
import pandas as pd

class NewsLoader:
    def __init__(self):
        # All configuration comes from config.py
        self.num_articles = NUM_ARTICLES
        self.language = LANGUAGE

    def load(self):
        try:
            # Use streaming for quick, memory-efficient sampling
            ds = load_dataset("stanford-oval/ccnews", split="train", streaming=True)
            filtered_articles = []
            total_checked = 0
            max_check = self.num_articles * 20  # avoid endless loop if not enough English articles

            for x in ds:
                total_checked += 1
                if x.get("language") == self.language:
                    filtered_articles.append({
                        "title": clean_text(x.get("title", "")),
                        "text": clean_text(x.get("plain_text", "")),
                        "date": x.get("date_publish", ""),
                        "publisher": x.get("site_name", ""),
                        "url": x.get("url", ""),
                        "language": x.get("language", "")
                    })
                    # Print progress every 5 articles
                    if len(filtered_articles) % 5 == 0:
                        print(f"Loaded {len(filtered_articles)} articles")

                    if len(filtered_articles) >= self.num_articles:
                        break
                if total_checked > max_check:
                    print("Stopping early: too few English articles found.")
                    break

            print(f"Checked {total_checked}, loaded {len(filtered_articles)} English articles")
            df = pd.DataFrame(filtered_articles)
            if df.empty:
                raise DataLoadError("Dataset returned zero records")
            return df

        except Exception as exc:
            import traceback
            print("Loader exception details:", traceback.format_exc())
            raise DataLoadError("Failed to load lightweight news sample") from exc
