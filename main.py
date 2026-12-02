import os

TEXT = "1% left and you are still scrolling. I am not dying, I am quitting."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
