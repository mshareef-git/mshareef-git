# Profile deployment

The files intended for `mshareef-git/mshareef-git` are:

- `README.md`
- `assets/`
- `generate_live.py`
- `.github/workflows/snake.yml`

The workflow runs on push, on demand, and daily. It renders current charts from GitHub's API, generates a red snake with a white contribution grid, then commits the resulting SVGs under `assets/live/`.

The image files in `assets/live/` begin as clearly labelled first-run placeholders. The first successful workflow run replaces them with actual values. No extra token is required when the repository allows GitHub Actions to write repository contents.

The source banner and character PNGs in the workspace root are backups; the README uses the copies in `assets/`.
