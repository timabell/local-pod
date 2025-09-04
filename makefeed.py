#!/usr/bin/env python3
# Requires: pip install feedgen mutagen

import argparse, os, hashlib, glob, sys
from mutagen.mp3 import MP3
from mutagen.mp4 import MP4
from mutagen.oggvorbis import OggVorbis
from feedgen.feed import FeedGenerator
from urllib.parse import urljoin, quote

def get_audio_files(folder):
    """Find all audio files in folder and subfolders"""
    audio_files = []
    extensions = ['*.mp3', '*.m4a', '*.ogg']
    
    for ext in extensions:
        # Search in folder and all subfolders
        pattern = os.path.join(folder, '**', ext)
        audio_files.extend(glob.glob(pattern, recursive=True))
    
    return sorted(audio_files)

def get_audio_metadata(filepath):
    """Extract title from audio file metadata"""
    try:
        if filepath.lower().endswith('.mp3'):
            f = MP3(filepath)
            return f.get("TIT2", os.path.splitext(os.path.basename(filepath))[0])
        elif filepath.lower().endswith('.m4a'):
            f = MP4(filepath)
            return f.get("\xa9nam", [os.path.splitext(os.path.basename(filepath))[0]])[0]
        elif filepath.lower().endswith('.ogg'):
            f = OggVorbis(filepath)
            return f.get("title", [os.path.splitext(os.path.basename(filepath))[0]])[0]
    except:
        pass
    return os.path.splitext(os.path.basename(filepath))[0]

def main():
    ap = argparse.ArgumentParser(description="Generate RSS podcast feed from audio files.")
    ap.add_argument("--name", required=True, help="Podcast name")
    ap.add_argument("--base-url", required=True, help="Base URL (e.g. http://192.168.1.10:8000/)")
    ap.add_argument("source_folder", help="Folder containing audio files")
    args = ap.parse_args()

    base = args.base_url if args.base_url.endswith("/") else args.base_url + "/"
    
    # Find all audio files in the source folder
    audio_files = get_audio_files(args.source_folder)
    
    if not audio_files:
        print(f"No audio files found in {args.source_folder}", file=sys.stderr)
        return

    fg = FeedGenerator()
    fg.load_extension('podcast')
    fg.title(args.name)
    fg.link(href=base, rel="alternate")
    fg.description(f"{args.name} feed - {len(audio_files)} episodes")
    fg.language("en")

    for path in sorted(audio_files, reverse=True):
        if not os.path.isfile(path):
            continue
            
        print(f"Processing: {path}", file=sys.stderr)
        
        title = get_audio_metadata(path)
        size = os.stat(path).st_size
        
        # Use relative path from source folder for URL
        rel_path = os.path.relpath(path, args.source_folder)
        url = urljoin(base, quote(rel_path))
        guid = hashlib.sha1((rel_path + str(size)).encode()).hexdigest()
        
        # Determine MIME type
        ext = os.path.splitext(path)[1].lower()
        mime_type = {
            '.mp3': 'audio/mpeg',
            '.m4a': 'audio/mp4',
            '.ogg': 'audio/ogg'
        }.get(ext, 'audio/mpeg')

        fe = fg.add_entry()
        fe.id(guid)
        fe.title(str(title))
        fe.enclosure(url, str(size), mime_type)

    print(fg.rss_str(pretty=True).decode())

if __name__ == "__main__":
    main()

