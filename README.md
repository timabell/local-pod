# Local Podcast Feed Generator

A simple tool to generate RSS podcast feeds from local audio files and serve them over HTTP.

## Features

- Generate RSS podcast feeds from MP3, M4A, OGG audio files
- Serve feeds and audio files via local HTTP server
- Portable scripts that work from any directory
- Automatic metadata extraction from audio files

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

2. Make scripts executable:
   ```bash
   chmod +x make-feed.sh serve.sh
   ```

## Usage

### Generate a podcast feed

```bash
/path/to/make-feed.sh
```

This script can be called from any directory containing audio files. It will:
- Process all `*.m4a`, `*.mp3`, and `*.ogg` files in the script's directory
- Generate a `feed.xml` file in your current working directory
- Use the base URL `http://x15:8000/` (modify in script as needed)

### Serve the feed and audio files

```bash
/path/to/serve.sh
```

This script can also be called from any directory. It starts an HTTP server on port 8000 serving files from your current working directory.

### Manual usage

You can also use the Python script directly:

```bash
./makefeed.py --name "My Podcast" --base-url "http://localhost:8000/" *.mp3 > feed.xml
```

## Files

- `makefeed.py` - Main Python script for generating RSS feeds
- `make-feed.sh` - Convenience script to generate feed with predefined settings
- `serve.sh` - Simple HTTP server for serving feeds and audio files
- `deps.sh` - Dependency installation script

## Example Workflow

1. Place your audio files (MP3, M4A, OGG) in any directory
2. Navigate to that directory
3. Run `/path/to/local-pod/make-feed.sh` to generate the feed
4. Run `/path/to/local-pod/serve.sh` to start the server
5. Access your podcast feed at `http://localhost:8000/feed.xml`

The scripts are designed to work from anywhere - they will find the audio files in the repo directory and output the feed to your current location.

## License

MIT License - see LICENSE file for details.
