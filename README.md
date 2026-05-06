# LNL3D Wiki

This is the official Wiki of LNL3D — a customer-facing documentation site for LNL3D 3D printers (Vulcan D3, TL-D3 Pro, TL-D5, TL-D6, H2).

---

## First-Time Setup

Before you can run the wiki locally, install the required Python packages. You only need to do this once:

```bash
pip install mkdocs-material mkdocs-video mkdocs-macros-plugin
```

---

## Starting the Local Server

Run this command from the root of the project folder:

```bash
mkdocs serve
```

Then open your browser and go to:

```
http://127.0.0.1:8000
```

The site will **automatically refresh** in your browser whenever you save a change to any page or config file.

> **Note:** If you edit `main.py` (the guide template macros), you must **stop and restart** the server for those changes to take effect.

---

## Stopping the Server

In the terminal where the server is running, press:

```
Ctrl + C
```

That's it — the server shuts down immediately.

---

## Building & Deploying

| Task | Command |
|------|---------|
| Build static site locally | `mkdocs build` |
| Deploy to GitHub Pages | `mkdocs gh-deploy --force` |

> Deployment also runs automatically via GitHub Actions whenever you push to `main` or `master`.

---

## Folder Overview

| Folder / File | What it is |
|---------------|-----------|
| `docs/` | All wiki page content (Markdown files) |
| `docs/assets/` | Images used throughout the wiki |
| `mkdocs.yml` | Site configuration and navigation structure |
| `main.py` | Guide step/template macros (Dozuki-style) |
| `docs/stylesheets/dozuki.css` | Brand styles and custom design |
| `site/` | Auto-generated build output — do not edit directly |
