# Local Podcast Feed Generator

A simple tool to generate RSS podcast feeds from local audio files and serve them over HTTP.

## Features

- Generate RSS podcast feeds from MP3, M4A, OGG audio files
- Recursive search through subfolders for audio files
- Serve feeds and audio files via local HTTP server
- Portable scripts that work from any directory
- Automatic metadata extraction from audio files
- Progress logging during feed generation

## Requirements

- Python 3
- Required Python packages: `feedgen`, `mutagen`

## Setup

1. Install dependencies:
   ```bash
   ./deps.sh
   ```
   
   Or manually:
   ```bash
   pip install feedgen mutagen
   ```

## Usage

### Generate a podcast feed

```bash
./makefeed.py --name "My Podcast" --base-url "http://localhost:8000/" /path/to/audio/folder > feed.xml
```

The script:
- Takes a folder path and recursively searches for all `*.m4a`, `*.mp3`, and `*.ogg` files (including subfolders)
- Outputs RSS feed XML to stdout
- Shows progress by printing each processed file path to stderr
- Preserves subfolder structure in URLs

**Important:** Podcast clients like AntennaPod identify unique podcasts by the feed URL. Use different feed filenames for each audio folder to create separate podcast subscriptions:

```bash
# Different podcasts from different folders
./makefeed.py --name "Podcast A" --base-url "http://localhost:8000/" /path/to/folder-a > podcast-a.xml
./makefeed.py --name "Podcast B" --base-url "http://localhost:8000/" /path/to/folder-b > podcast-b.xml
```

### Serve the feed and audio files

```bash
/path/to/serve.sh
```

This script can be called from any directory. It starts an HTTP server on port 8000 serving files from your current working directory.

## Files

- `makefeed.py` - Main Python script for generating RSS feeds
- `serve.sh` - Simple HTTP server for serving feeds and audio files
- `deps.sh` - Dependency installation script

## Example Workflow

1. Place your audio files (MP3, M4A, OGG) in any directory (subfolders are supported)
2. Navigate to where you want the `feed.xml` file created
3. Generate the feed:
   ```bash
   /path/to/local-pod/makefeed.py --name "My Podcast" --base-url "http://localhost:8000/" /path/to/audio/folder > feed.xml
   ```
4. Start the server:
   ```bash
   /path/to/local-pod/serve.sh
   ```
5. Access your podcast feed at `http://localhost:8000/feed.xml`

The tools are designed to work from anywhere:
- `makefeed.py` recursively searches the specified folder for audio files
- `serve.sh` serves files from your current working directory
- Feed generation shows progress by listing each processed file

## License

MIT License - see LICENSE file for details.
