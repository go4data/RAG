import os
import time

folder = r"c:\Users\mm osman\Desktop\RAG\frontend\public\images"
files = os.listdir(folder)

# Get modification times for a few files of each type
pexels_files = sorted([os.path.join(folder, f) for f in files if f.startswith("pexels")])
property_files = sorted([os.path.join(folder, f) for f in files if f.startswith("property")])

print("Pexels files (first 5):")
for f in pexels_files[:5]:
    mtime = time.ctime(os.path.getmtime(f))
    print(f"  {os.path.basename(f)}: {mtime}")

print("\nProperty files (first 5):")
for f in property_files[:5]:
    mtime = time.ctime(os.path.getmtime(f))
    print(f"  {os.path.basename(f)}: {mtime}")

print("\nProperty files (last 5):")
for f in property_files[-5:]:
    mtime = time.ctime(os.path.getmtime(f))
    print(f"  {os.path.basename(f)}: {mtime}")
