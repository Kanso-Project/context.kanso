# `context.kanso` Agent Rules (`AGENTS.md`)

> **Master Rules:** Follow [`../development.kanso/AGENTS.md`](../development.kanso/AGENTS.md) ([GitHub](https://github.com/Kanso-Project/development.kanso/blob/main/AGENTS.md)). Place optional machine-local notes in gitignored `AGENTS.local.md`.

## 1. Standalone Verification & Test Commands

```bash
ruff check --select E9,F63,F7,F82,F811,F405,F541 .
python3 -W default -m pytest tests -v
python3 -m compileall -q .
kodi-addon-checker . --branch omega --skip-dependency-checks  # optional if installed
```

## 2. Purpose & Extension Points (`addon.xml`)

- **Add-on ID:** `context.kanso` (*Kanso Context Menu*, published to `omega/` and `piers/`).
- **Extension:** `kodi.context.item` (`default.py`) providing widget-aware anime actions across Kodi Home widgets and `MyVideoNav`.

## 3. Dependency (`C-27`) & IPC Contracts

- **`<requires>`:** Strictly `xbmc.python` (`3.0.1`).
- **Don't** add `<import addon="plugin.video.kanso"/>` or import `resources.*` from `plugin.video.kanso`.
- **Do** invoke `plugin.video.kanso` routes via `xbmc.executebuiltin()` (`ActivateWindow(Videos,...,return)` on Home widgets vs. `Container.Update(...)` inside `MyVideoNav`; `RunPlugin(...)` for modals) and query `info.db`/`mappings.db` strictly read-only (`mode=ro`).

## 4. Key Entrypoints & Assets

- `default.py`: Context menu dispatcher reading `sys.listitem` properties and routing actions cleanly.
- `resources/images/`: Studio logos (494 deduplicated PNGs per style, 0 case collisions), genre icons, and 8 icon themes. *(Duplicate alias PNG consolidation across the 8 icon themes is tracked in [`../development.kanso/docs/IDEAS_AND_ROADMAP.md`](../development.kanso/docs/IDEAS_AND_ROADMAP.md) for a coordinated future release.)*
- `scripts/harvest_anime_studios.py`, `scripts/generate_missing_studios.py`: Maintainer studio-artwork helper scripts (auto-resolving repo root via `__file__`).

## 5. Repository Invariants (Don't / Do)

- **Widget-Safe Navigation:** **Don't** call `Container.Update(...)` from Kodi Home screen widgets (fails outside `MyVideoNav`). **Do** detect window context and dispatch `ActivateWindow(Videos,...,return)` from Home.
- **Asset & Packaging Hygiene:** **Don't** introduce case-insensitive filename collisions or ship `scripts/`/`tests/`/`docs/` in release ZIPs. **Do** keep `addon.xml`, `changelog.txt`, and `LICENSE.txt` LF, no BOM, `0644`.
- **Git Signing:** Pass `--no-gpg-sign` on `git commit` and `--no-sign` on `git tag` in automated environments without GPG access.

See [README.md](README.md) and [docs/README.md](docs/README.md).
