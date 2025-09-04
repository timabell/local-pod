#!/usr/bin/env python3
# Requires: pip install feedgen mutagen

import argparse, os, hashlib
from mutagen.mp3 import MP3
from feedgen.feed import FeedGenerator
from urllib.parse import urljoin, quote

def main():
    ap = argparse.ArgumentParser(description="Generate RSS podcast feed from MP3s.")
    ap.add_argument("--name", required=True, help="Podcast name")
    ap.add_argument("--base-url", required=True, help="Base URL (e.g. http://192.168.1.10:8000/)")
    ap.add_argument("mp3s", nargs="+", help="MP3 files")
    args = ap.parse_args()

    base = args.base_url if args.base_url.endswith("/") else args.base_url + "/"

    fg = FeedGenerator()
    fg.load_extension('podcast')
    fg.title(args.name)
    fg.link(href=base, rel="alternate")
    fg.description(f"{args.name} feed")
    fg.language("en")

    for path in sorted(args.mp3s, reverse=True):
        if not os.path.isfile(path):
            continue
        f = MP3(path)
        title = f.get("TIT2", os.path.splitext(os.path.basename(path))[0])
        size = os.stat(path).st_size
        url = urljoin(base, quote(os.path.basename(path)))
        guid = hashlib.sha1((os.path.basename(path) + str(size)).encode()).hexdigest()

        fe = fg.add_entry()
        fe.id(guid)
        fe.title(str(title))
        fe.enclosure(url, str(size), "audio/mpeg")

    print(fg.rss_str(pretty=True).decode())

if __name__ == "__main__":
    main()

