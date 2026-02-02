## News Topic Discovery App

### How to run:

1. Install dependencies
   pip install -r requirements.txt

2. Start application
   streamlit run app.py

Config values can be changed in config.py
Logs are written to logs/app.log

### Design Decisions & Tradeoffs:

Keep It Simple and Configurable:
I put all the key settings (number of articles, language, topics, etc.) in one config file. This way, tweaking the app for different sizes or settings is super easy—just change the config, no need to hunt for values in the code.

### Efficient Data Loading:
The Common Crawl News dataset is huge, so instead of trying to load everything, I use HuggingFace’s streaming mode to grab a small, workable chunk at a time. This makes development fast, keeps memory usage low, and means if I hit an error, I’m not waiting forever to debug.

### Modular Structure:
Code is split out into clean folders for loading data, topic modeling, helpers, and the streaming utility. That makes it easy to swap out models, add features, or fix bugs without breaking other parts.

### Fast & Explainable Clustering:
I went with TF-IDF and KMeans for finding topics. It’s quick, simple, and works well enough for demos or prototypes. It also doesn’t require a beefy machine—just gets the job done. If needed, I can swap in more advanced models later.

### Quick UI with Streamlit:
Streamlit is used for the interface so I can show results, test ideas, and demo the workflow without worrying about building a full web app from scratch.

### Graceful Error Handling:
There are checks and custom error messages to make sure the app doesn’t just crash if there’s missing data or weird records. Instead, it tells you what happened.

### Simulated Streaming:
There’s a button that lets you “ingest” a few new articles at a time, mimicking how new info might be added in a real system. It’s a simple way to demo streaming behavior without a full backend pipeline.



## Next Steps If This Was a Real Project

### Make Streaming Real:
I’d set up a background job or a scheduled task to keep fetching new articles and updating topics automatically, instead of just simulating it with a button.

### Let Topics Evolve:
Instead of just assigning new articles to old topics, I’d let clusters be retrained or updated regularly so the system adapts to new stories and trends.

### Upgrade the Text Models:
For smarter, more nuanced topics, I’d try out embeddings or LLM-powered clustering, especially as the app grows or if we need to support more languages.

### Better Metadata Handling:
I’d filter for records that actually have useful metadata, or try to fill in blanks where possible, so the results look more complete.

### Enhance the UI:
Add features like searching, filtering by time or publisher, or letting users “follow” topics as the news changes.

### Add Monitoring:
I’d build in checks and dashboards to make sure everything’s running smoothly and to catch issues early.

## UI:

<img width="1450" height="1011" alt="Screenshot 2026-02-02 at 4 16 21 PM" src="https://github.com/user-attachments/assets/ae4d503e-33e1-49da-bbaa-4fca36bfd51a" />

<img width="1379" height="990" alt="Screenshot 2026-02-02 at 4 19 27 PM" src="https://github.com/user-attachments/assets/fbbf32a5-2653-4672-ad5d-b2ed258a8e8e" />

<img width="844" height="980" alt="Screenshot 2026-02-02 at 4 19 38 PM" src="https://github.com/user-attachments/assets/3402a9e9-7bbb-49dc-b232-0bec297f4a32" />









