# Repository Guidelines

- **Keep Plugin Version in Sync:** Whenever updating `CHANGELOG.md` for a new version or preparing a push/release with a new version number, always update the PEP 723 header (`# version = "X.Y.Z"`) in `kobra_van_kenorca_plugin.py` using:
  ```bash
  python3 scripts/bump_version.py <X.Y.Z>
  ```
- `kobra_van_kenorca_plugin.py`'s `# version = "..."` must always match the latest `## vX.Y.Z` heading in `CHANGELOG.md`.
- Run `python3 -m unittest test_postprocess.py` inside the sandbox before pushing.
