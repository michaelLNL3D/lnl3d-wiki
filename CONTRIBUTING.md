# Contributing to the LNL3D Wiki

This guide covers the conventions and structure you need to follow when adding or editing pages on the LNL3D Wiki.

## Quick Start

```bash
pip install mkdocs-material mkdocs-video mkdocs-macros-plugin
mkdocs serve          # local preview at http://localhost:8000
mkdocs build          # build static site into site/
```

---

## Project Structure

```
LNL3D_WIKI/
├── mkdocs.yml                  # Site config — nav, theme, plugins
├── main.py                     # Jinja2 macros for Dozuki-style guides
├── CLAUDE.md                   # AI assistant instructions
├── CONTRIBUTING.md             # ← You are here
├── docs/
│   ├── index.md                # Home page
│   ├── stylesheets/
│   │   └── dozuki.css          # All custom CSS (brand tokens, guide layout, home page)
│   ├── javascripts/
│   │   └── extra.js            # Custom JS (title click → home)
│   ├── assets/                 # All images (see Image Organization below)
│   ├── getting-started/        # New user onboarding
│   ├── firmware/               # Firmware docs
│   ├── maintenance/            # Dozuki-style step-by-step guides
│   ├── idex/                   # IDEX dual extrusion guides
│   ├── troubleshooting/        # Issue diagnosis & fixes
│   └── reference/              # Specs, wiring, materials, G-code
└── site/                       # Build output (do not edit directly)
```

---

## Image Organization

Images live in `docs/assets/` and are organized into three categories:

### 1. Shared — `assets/shared/`

Branding and assets used site-wide (logo, icons).

```
assets/shared/
├── LNL.png       # Logo (used in header, home page)
└── LNL.jpg
```

### 2. Reusable — `assets/<category>/`

Photos that appear on multiple pages. Organized by what they show, not which page uses them.

```
assets/hardware/          # Board, driver, sensor close-ups
├── 2209.png              # TMC2209 stepper driver
├── 4988.png              # A4988 stepper driver
├── TJC.png               # TJC LCD board
├── DWN.png               # DWN LCD board
├── mechanical.png        # Mechanical endstop sensor
├── optical.png           # Optical endstop sensor
└── xloader.png           # XLoader flashing tool

assets/lcd/               # LCD screenshots (firmware, IDEX, settings)
├── home.jpg              # Main menu screen
├── tools.jpg             # Tools menu
├── settings.jpg          # Settings screen
└── idex-modes.jpg        # Dual Material / Duplication / Mirror
```

### 3. Page-specific — `assets/<section>/<page>/`

Photos that belong to a single guide. The folder path mirrors the page's location in `docs/`.

```
assets/getting-started/unboxing/      # → docs/getting-started/unboxing.md
├── printer-base.jpg
├── accessory-box.jpg
├── extruder-e1.jpg
└── ...

assets/maintenance/nozzle-replacement/ # → docs/maintenance/nozzle-replacement.md
├── heat-nozzle.jpg
└── ...

assets/troubleshooting/thermal/        # → docs/troubleshooting/thermal.md
└── ...
```

### Naming conventions

| Rule | Example |
|------|---------|
| Lowercase, hyphens, no spaces | `gantry-mounted-rear.jpg` not `Gantry Mounted Rear.jpg` |
| Descriptive of content | `voltage-switch.jpg` not `IMG_4523.jpg` |
| JPEG for photos, PNG for diagrams/screenshots | `.jpg` for camera shots, `.png` for UI captures |
| Max 1200px on longest side | Resize before committing — keeps repo lean |
| Quality 80–85% for JPEG | Good balance of size vs clarity |

### How image paths work

**In Dozuki macros** (maintenance/procedure pages), images are referenced from the project root without a leading slash:

```python
{{ step(1, "Step Title",
    images=["assets/getting-started/unboxing/printer-base.jpg"],
) }}
```

The macro's `resolve_img()` function converts these to root-relative URLs (`/assets/...`) in the built HTML.

**In standard Markdown** pages, use relative paths from the file's location:

```markdown
![Alt text](../assets/hardware/2209.png){ width="400" }
```

---

## Page Types

### Standard pages (Getting Started, Reference, Troubleshooting)

Use normal MkDocs Markdown with Material theme features:

- **Admonitions** — `!!! warning`, `!!! info`, `!!! tip`, `!!! danger`
- **Content tabs** — `=== "Tab 1"` / `=== "Tab 2"` (e.g., Cura vs PrusaSlicer)
- **Tables** — Standard markdown tables
- **Task lists** — `- [x] Completed` / `- [ ] Not done`
- **Collapsible sections** — `??? note "Click to expand"`

### Dozuki guide pages (Maintenance, Installation, Procedures)

Use the Jinja2 macros from `main.py` for iFixit-style step-by-step layout:

```markdown
---
hide:
  - toc
---

{{ guide_header("Page Title", models="Vulcan D3 / TL-D3 Pro", time="15 min", difficulty="moderate") }}

{{ guide_requirements(
    tools=["4mm Allen wrench", "Heat-resistant gloves"],
    parts=["Replacement nozzle — $2.00"],
) }}

{{ step(1, "Step Title",
    images=["assets/<section>/<page>/photo.jpg"],
    bullets=[
        "Plain instruction",
        ("red", "Warning-level instruction"),
        ("green", "Success indicator"),
    ],
    warning="Warning callout",
    info="Info callout",
    danger="Danger callout",
) }}

{{ guide_footer(
    links=[("Related Guide", "path/to/guide.md")],
    message="Procedure Complete",
) }}
```

**Key rules:**
- Always include `hide: - toc` in frontmatter (the guide layout replaces the TOC)
- `guide_footer()` must be the **last** macro call (it injects the lightbox JS)
- Bullet colors: `red`, `orange`, `yellow`, `green`, `blue`, `light-blue`, `violet`, `black`
- Difficulty levels: `easy`, `moderate`, `difficult`

---

## Adding a New Page

1. **Create the markdown file** in the appropriate `docs/` subdirectory
2. **Create an image folder** at `docs/assets/<section>/<page>/` if the page has photos
3. **Add images** — resize to 1200px max, JPEG quality 80–85%
4. **Update `mkdocs.yml`** — add the page to the `nav:` section in the correct position
5. **Build and preview** — `mkdocs serve` to verify everything renders
6. **Commit** — images and markdown in the same commit

### Example: Adding a belt tensioning guide

```bash
# 1. Create the page
touch docs/maintenance/belt-tensioning.md

# 2. Create image folder
mkdir -p docs/assets/maintenance/belt-tensioning

# 3. Add resized images to the folder

# 4. Update mkdocs.yml nav:
#   - Maintenance:
#     - Belt Tensioning: maintenance/belt-tensioning.md

# 5. Preview
mkdocs serve
```

---

## Extracting Images from PDFs

Reference PDFs are stored in `PDF Guides/`. To extract images for wiki pages:

```python
import fitz  # pip install pymupdf
from PIL import Image

doc = fitz.open("PDF Guides/your-guide.pdf")
page = doc[0]
for i, img in enumerate(page.get_images(full=True)):
    xref = img[0]
    base = doc.extract_image(xref)
    with open(f"extracted_{i:02d}.{base['ext']}", "wb") as f:
        f.write(base["image"])
```

Then resize with Pillow before adding to `docs/assets/`:

```python
from PIL import Image
img = Image.open("extracted_00.jpeg")
img.thumbnail((1200, 1200), Image.LANCZOS)
img.save("docs/assets/section/page/descriptive-name.jpg", "JPEG", quality=82)
```

---

## CSS & Theming

All custom styles are in `docs/stylesheets/dozuki.css`. Key brand tokens:

| Variable | Value | Usage |
|----------|-------|-------|
| `--lnl-teal` | `#2b8a9e` | Primary brand color, headers, links |
| `--lnl-gold` | `#d4a828` | Accent, hover states, badges |
| `--lnl-sage` | `#8fadb0` | Secondary accents |
| `--lnl-slate` | `#1f2937` | Dark text, footer |
| `--font-display` | Outfit | Headings, hero text |
| `--font-body` | DM Sans | Body text, instructions |

---

## Deployment

Pushing to `main` triggers GitHub Actions (`.github/workflows/ci.yml`) which runs `mkdocs gh-deploy --force`. The site is served at `https://lnl3d.github.io`.

Do not edit files in `site/` directly — they are overwritten on every build.
