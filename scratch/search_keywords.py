import os

dir_path = r"c:\Users\mm osman\Desktop\RAG"
keywords = ["download", "requests", "urlretrieve", "image", "photo", "jpg", "png", "pexels"]

for f in os.listdir(dir_path):
    if f.endswith(".py"):
        path = os.path.join(dir_path, f)
        try:
            with open(path, "r", encoding="utf-8") as file:
                content = file.read()
                found = [k for k in keywords if k in content]
                if found:
                    print(f"{f} contains: {found}")
        except Exception as e:
            print(f"Error reading {f}: {e}")
