# Grok Photo Sorter

A local tool that uses **Grok vision** (xAI API) to sort your photos into folders, similar to [claude-photo-sorter](https://github.com/kairothq/claude-photo-sorter).

## Features
- Scans a folder of photos (Google Photos Takeout, any folder)
- Uses Grok to categorize each photo (Selfies, Food, Travel, Screenshots, etc.)
- Detects near-duplicates / burst shots
- Creates sorted copies (never touches originals)
- Simple local progress output

## Setup
1. Get an xAI API key from [console.x.ai](https://console.x.ai)
2. `export XAI_API_KEY=your_key_here`
3. `pip install -r requirements.txt`
4. `python sorter.py /path/to/your/photos`

## How it works
- Generates small previews
- Sends previews to Grok for category labels
- Copies files into category folders
- Puts potential duplicates in `_Review`

**Privacy**: Previews are sent to the xAI API. Originals stay on your machine.
