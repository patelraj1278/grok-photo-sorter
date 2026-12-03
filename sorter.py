#!/usr/bin/env python3
"""
Grok Photo Sorter — starter version
Sorts photos using Grok vision API.
"""

import os
import sys
import shutil
from pathlib import Path
from PIL import Image
import base64
import io

try:
    from xai_sdk import Client
    from xai_sdk.chat import user, image
except ImportError:
    print("Install xai-sdk: pip install xai-sdk")
    sys.exit(1)

def get_client():
    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        print("Set XAI_API_KEY environment variable")
        sys.exit(1)
    return Client(api_key=api_key)

def image_to_base64(img_path, max_size=512):
    img = Image.open(img_path)
    img.thumbnail((max_size, max_size))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=70)
    return base64.b64encode(buf.getvalue()).decode()

def categorize_with_grok(client, b64_image):
    chat = client.chat.create(model="grok-4")
    data_uri = f"data:image/jpeg;base64,{b64_image}"
    chat.append(
        user(
            "Categorize this photo into ONE of: Selfies, Food, Travel, Screenshots, Documents, Nature, People, Other. Reply with only the category name.",
            image(data_uri, detail="low")
        )
    )
    response = chat.sample()
    return response.content.strip()

def main():
    if len(sys.argv) < 2:
        print("Usage: python sorter.py /path/to/photos")
        return
    source = Path(sys.argv[1])
    if not source.exists():
        print(f"Folder not found: {source}")
        return

    client = get_client()
    output = source.parent / f"{source.name}_sorted"
    output.mkdir(exist_ok=True)

    image_exts = {'.jpg', '.jpeg', '.png', '.heic', '.webp'}
    photos = [p for p in source.rglob('*') if p.suffix.lower() in image_exts]

    print(f"Found {len(photos)} photos. Starting...")
    for i, photo in enumerate(photos[:20]):  # limit for demo
        try:
            b64 = image_to_base64(photo)
            category = categorize_with_grok(client, b64)
            cat_folder = output / category
            cat_folder.mkdir(exist_ok=True)
            shutil.copy2(photo, cat_folder / photo.name)
            print(f"[{i+1}/{min(20, len(photos))}] {photo.name} → {category}")
        except Exception as e:
            print(f"Error on {photo.name}: {e}")

    print(f"\nDone! Sorted copies in: {output}")

if __name__ == "__main__":
    main()
