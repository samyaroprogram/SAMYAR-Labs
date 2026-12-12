# QR Code Studio

A small Python command-line utility that encodes text or a URL as a PNG QR code.

## Requirements and run
- Python 3.9 or newer.
- Install the documented dependency: `python -m pip install -r requirements.txt` (or `python -m pip install "qrcode[pil]"`).
- Generate an image: `python main.py "https://example.com" --output example.png`.
- Optional settings: `--box-size 10` and `--border 4`.

## Manual checks
- Generate a QR image for a short text and open the PNG.
- Scan it with a QR reader and confirm the original text is recovered.
- Try a nested output path and confirm its directory is created.
- Try invalid box-size or border values and confirm a clear argument error.
- Run without the dependency installed and confirm installation instructions are printed.
