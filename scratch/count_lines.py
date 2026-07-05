import os
import json

folder = r"c:\Users\mm osman\Desktop\RAG\data"

for filename in os.listdir(folder):
    if filename.endswith(".jsonl"):
        path = os.path.join(folder, filename)
        try:
            with open(path, "r", encoding="utf-8") as f:
                lines = f.readlines()
                print(f"{filename}: {len(lines)} lines")
        except Exception as e:
            print(f"Error reading {filename}: {e}")
