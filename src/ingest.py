import os

def ingest(novels_dir):
    novels = {}
    for fn in os.listdir(novels_dir):
        if fn.endswith(".txt"):
            sid = fn.replace(".txt", "")
            with open(os.path.join(novels_dir, fn), "r", encoding="utf-8") as f:
                novels[sid] = f.read().lower()
    return novels
