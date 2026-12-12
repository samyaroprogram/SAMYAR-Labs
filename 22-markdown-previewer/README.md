# Safe Markdown Previewer

A small browser previewer for headings, paragraphs, unordered lists, emphasis, inline code, and links. It creates DOM nodes and text nodes directly; raw HTML is always displayed as text and never executed.

## Run
Open `index.html` in a modern browser. No build step or dependencies are required.

## Safety behavior
- Raw HTML is not parsed or inserted.
- Links are accepted only for `http:` and `https:` URLs.
- Generated links use `rel="noopener noreferrer"` when opened in a new tab.
- This is a deliberately small Markdown subset, not a full CommonMark implementation.

## Manual checks
- Enter headings, list items, `**bold**`, `*italic*`, and `` `code` ``.
- Enter `<img src=x onerror=alert(1)>`; it should appear as text.
- Enter `[safe](https://example.com)` and confirm it opens safely.
- Enter a `javascript:` link; it should remain plain text and not become clickable.
