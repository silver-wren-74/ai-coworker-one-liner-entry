import os

LINE = "My AI coworker cc'd 214 people 'per my last prompt' at 6:47; HR booked us both into Room 3 at nine."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
