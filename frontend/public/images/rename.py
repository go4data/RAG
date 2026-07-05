import os

folder = os.path.dirname(os.path.abspath(__file__))
files = os.listdir(folder)

# Filter pexels files
pexels_files = sorted([f for f in files if f.lower().startswith("pexels")])

print(f"Found {len(pexels_files)} pexels files to rename.")

# Check the existing property files
property_files = [f for f in files if f.lower().startswith("property")]
existing_nums = []
for f in property_files:
    name_part, ext = os.path.splitext(f)
    num_part = name_part[len("property"):]
    if num_part.isdigit():
        existing_nums.append(int(num_part))

start_num = 49
if existing_nums:
    max_num = max(existing_nums)
    print(f"Max existing property number: {max_num}")
    start_num = max_num + 1

print(f"Renaming will start from property{start_num}.jpg")

# Rename the files
for idx, pexels_file in enumerate(pexels_files):
    old_path = os.path.join(folder, pexels_file)
    ext = os.path.splitext(pexels_file)[1]
    new_name = f"property{start_num + idx}{ext}"
    new_path = os.path.join(folder, new_name)
    
    print(f"Renaming: {pexels_file} -> {new_name}")
    os.rename(old_path, new_path)

print("Renaming completed successfully!")
