# FlacFlow

Automatically converts FLAC files to ALAC and imports them to iTunes using XLD on macOS.

## How it works

- Scans subfolders for FLAC files
- Opens each FLAC with XLD (triggers your existing conversion setup)
- XLD converts FLAC → ALAC and imports to iTunes

## Setup

1. Update `ROOT_FOLDER` path in `flac_converter.py`
2. Make executable: `chmod +x flac_converter.py`
3. Set up cron job: `crontab -e`

```bash
# Run every 10 minutes
*/10 * * * * /usr/bin/python3 /path/to/flac_converter.py
```

## Requirements

- macOS
- XLD configured for FLAC → ALAC conversion
- Python 3

## Usage

Manual run:
```bash
python3 flac_converter.py
```