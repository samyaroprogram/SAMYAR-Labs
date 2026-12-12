# JSON Studio (JavaScript)

A browser-based JSON formatter, minifier, validator, and output copier. Parsing happens locally with the browser's JSON parser; no data is uploaded.

## Requirements and run
- Any modern browser
- Open `index.html` directly, or serve this folder with `python -m http.server 8000` and visit `http://localhost:8000`.

## Manual test checklist
- Pretty format adds two-space indentation.
- Minify removes unnecessary whitespace.
- Validate reports valid input and shows a useful parser error for invalid input.
- Copy works on secure localhost/browser contexts; fallback selects the output.
- Clear resets both editors.
