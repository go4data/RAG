import json

INPUT_FILE = "data/sampled_properties_new.jsonl"
OUTPUT_FILE = "data/sampled_properties_new_updated.jsonl"

TOTAL_IMAGES = 145

image_number = 1

with open(INPUT_FILE, "r", encoding="utf-8") as fin, \
     open(OUTPUT_FILE, "w", encoding="utf-8") as fout:

    for line in fin:
        property_data = json.loads(line)

        photos = []

        for _ in range(3):
            photos.append(f"/images/property{image_number}.jpg")

            image_number += 1

            if image_number > TOTAL_IMAGES:
                image_number = 1

        property_data["photos_url"] = photos

        fout.write(json.dumps(property_data, ensure_ascii=False) + "\n")

print("Finished!")