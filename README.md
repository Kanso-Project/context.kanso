# Kanso Context Menu (`context.kanso`)

Standalone widget-aware Kodi `kodi.context.item` global context menu add-on for the **Kanso-Project** Kodi 21 (**Omega**) and Kodi 22 (**Piers**) ecosystem.

## Overview

- **Widget-Aware Dispatch (`default.py`):** Uses `ActivateWindow(Videos,...,return)` when invoked from Kodi Home widgets, `Container.Update(...)` inside `MyVideoNav`, and `RunPlugin(...)` for modal actions.
- **Zero Circular Dependencies:** Declares only `xbmc.python` in `addon.xml` and reads shared SQLite metadata (`info.db` / `mappings.db`) strictly in read-only URI mode.
- **Artwork Assets:** Ships deduplicated anime studio logos, genre artwork, and 8 icon themes with zero case-insensitive filename collisions.

## Verification

```bash
ruff check --select E9,F63,F7,F82,F811,F405,F541 .
python3 -W default -m pytest tests -v
python3 -m compileall -q .
```

See [AGENTS.md](AGENTS.md), [docs/README.md](docs/README.md), and [`Kanso-Project/development.kanso`](https://github.com/Kanso-Project/development.kanso).

## License

Licensed under **GPL-3.0-or-later** (see [LICENSE.txt](LICENSE.txt)).
