#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
"$SCRIPT_DIR/makefeed.py" --name twir-ai --base-url http://x15:8080/ *.m4a *.mp3 *.ogg > feed.xml
