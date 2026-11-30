# Publish this profile README

Copy these files into the root of your `mshareef-git/mshareef-git` profile repository:

- `README.md`
- `assets/` (the whole directory)
- `.github/workflows/snake.yml`

Keep the same relative paths. Commit and push the files, then run **Actions → Generate contribution snake → Run workflow** once. The workflow publishes `snake.svg` to an `output` branch and refreshes it daily. The snake image in the README will appear after the first successful run.

The stats cards, language breakdown, activity graph, follower count, and star badges load current data from their image services. Their caches mean updates may take a few hours to appear. The project descriptions and toolkit are editable text and SVG assets; they do not update automatically.

To change text in the custom SVGs, edit `make_assets.py` and run `python make_assets.py`, then commit the regenerated files in `assets/`.
