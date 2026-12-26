
import hashlib
import io
import time
from pathlib import Path

import requests
from ddgs import DDGS
from PIL import Image


CLASSES = {
    "Alan Grant": "Alan Grant photos",
    "Claire Dearing": "Claire Dearing photos",
    "Ellie Sattler":"Ellie Sattler photos",
    "Ian Malcom":"Ian Malcom photos"
}
IMAGES_PER_CLASS = 100
OUTPUT_DIR = Path("dataset")
MIN_SIZE = 128  # for skipping images < 128px


def search(query, max_results):
    
    try:
        results = DDGS().images(query, max_results=max_results)
        return [r["image"] for r in results]
    except Exception as e:
        print(f"Search failed for '{query}': {e}")
        return []


def download(url):
    try:
        r = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        img = Image.open(io.BytesIO(r.content)).convert("RGB")
    except Exception:
        return None
    return img if min(img.size) >= MIN_SIZE else None


def main():
    seen = set()  

    for name, query in CLASSES.items():
        folder = OUTPUT_DIR / name
        folder.mkdir(parents=True, exist_ok=True)

        for f in folder.glob("*.jpg"):
            seen.add(f.stem)
        count = len(list(folder.glob("*.jpg")))

        for url in search(query, IMAGES_PER_CLASS * 2):
            if count >= IMAGES_PER_CLASS:
                break
            img = download(url)
            if img is None:
                continue
            digest = hashlib.md5(img.tobytes()).hexdigest()
            if digest in seen:
                continue
            seen.add(digest)
            img.save(folder / f"{digest}.jpg", "JPEG", quality=95)
            count += 1

        print(f"{name}: {count} images in {folder}")
        time.sleep(2)  # be gentle, to avoid rate limits


if __name__ == "__main__":
    main()