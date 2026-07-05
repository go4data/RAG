import os

folder = r"c:\Users\mm osman\Desktop\RAG\frontend\public\images"
files = os.listdir(folder)

pexels_files = [f for f in files if f.startswith("pexels")]
property_files = [f for f in files if f.startswith("property")]
other_files = [f for f in files if not f.startswith("pexels") and not f.startswith("property")]

print(f"Total files: {len(files)}")
print(f"Pexels files: {len(pexels_files)}")
print(f"Property files: {len(property_files)}")
print(f"Other files: {len(other_files)}")
if other_files:
    print(f"Other files: {other_files}")
