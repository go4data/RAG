import os
import re

folder = r"c:\Users\mm osman\Desktop\RAG\frontend\public\images"
files = os.listdir(folder)

property_nums = []
for f in files:
    m = re.match(r"^property(\d+)\.jpg$", f, re.IGNORECASE)
    if m:
        property_nums.append(int(m.group(1)))

property_nums.sort()
print("Existing property numbers:", property_nums)
print(f"Min: {min(property_nums) if property_nums else None}, Max: {max(property_nums) if property_nums else None}")
print(f"Missing numbers: {set(range(1, len(property_nums) + 1)) - set(property_nums)}")
