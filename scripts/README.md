# Profile artwork and buttons

All graphics and button faces are local, static SVG. The root README uses linked
images for button-style actions, keeping normal link semantics without CSS or
JavaScript. `<picture>` elements select light/dark variants and compact artwork.

Generate all 78 assets with Python 3.10 or newer:

```sh
python3 scripts/generate-profile-assets.py
```

Verify generated files without changing them:

```sh
python3 scripts/generate-profile-assets.py --check
```

The previous `generate-project-covers.py` command remains an alias.

- `THEMES` controls shared colors. Each project also has its own accent pair.
- `PROJECTS` and `illustration` define project covers and conceptual interfaces.
- `WORKFLOW` defines the 14 workflow stages, captions, practices, and deliverables.
  `render_approach` groups those stages into six phases for a shorter overview.
  Keep the detailed text in the root README aligned when changing stages.
- `BUTTONS` defines labels, widths, and primary/secondary button faces. Actual URLs
  and descriptive link text live in the README. Buttons have theme variants but
  intentionally retain a fixed, readable size on phones.
- `render_banner` and `render_connect` define the intro and contact artwork.
- `assets/rizvi.jpeg` is the permanent portrait source. The generator embeds its
  original bytes in each banner, with no image processing or external SVG images.
- Project illustrations explain concepts; they are not screenshots or results.

The README uses fluid image widths and compact full-width records for contacts,
papers, and secondary projects. GitHub controls the outer profile column; keep
the graphics' aspect ratios short instead of trying to override its page CSS.
All contact addresses remain plain, copyable text without invisible separators.

The reference CV folder and the original portrait in the repository root are not
required for generation or display. Keep `assets/rizvi.jpeg`.
