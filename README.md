# ic334.github.io

Personal site for Isaac Cervantes, Analytics Engineer.

**Live:** https://ic334.github.io/

## Structure

- `index.html` — the entire site (single file: markup, styles, and the hero canvas animation inline).
- `assets/portrait.jpg` / `assets/portrait.webp` — the About photo (`<picture>` serves WebP with a JPEG fallback).
- `assets/og-image.jpg` — the link-preview image (LinkedIn, Slack, texts). Built from `tools/og-image/og.html`: edit the text there, run `python3 tools/og-image/render.py`, then bump the `?v=` number on `og:image` in `index.html` and `resume/index.html`.

## Editing

It's one static HTML file. Edit `index.html`, commit to `main`, and GitHub Pages redeploys automatically.
