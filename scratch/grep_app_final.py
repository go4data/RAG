import sys
sys.stdout.reconfigure(encoding='utf-8')

path = r"c:\Users\mm osman\Desktop\RAG\app_final.py"
with open(path, "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        if any(kw in line.lower() for kw in ["download", "image", "photo", "jpg", "png", "pexels"]):
            print(f"{i}: {line.strip()}")
