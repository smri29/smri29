# Profile artwork

All artwork is local, static SVG. GitHub selects light/dark and desktop/compact
variants through the README's `<picture>` elements. No external image service,
JavaScript, build pipeline, or credentials are required to display the profile.

Regenerate all 36 assets with Python 3.10 or newer:

```sh
python3 scripts/generate-profile-assets.py
```

Verify that generated files match their source without changing anything:

```sh
python3 scripts/generate-profile-assets.py --check
```

The previous `generate-project-covers.py` command remains an alias.

- Edit `THEMES` to change colors across the whole system.
- Edit `PROJECTS` and `DRAWINGS` to change project cover text and illustrations.
- Edit `render_banner`, `render_connect`, or `render_approach` for other panels.
- `assets/rizvi.jpeg` is the permanent portrait source. The generator embeds its
  original bytes in each banner so there are no external SVG image references.
- Project illustrations explain concepts; they are not screenshots or results.
- Visible project details, publication links, and experience live in the root README.

The reference CV folder and the original portrait in the repository root are not
required for generation or display. Keep `assets/rizvi.jpeg`.
