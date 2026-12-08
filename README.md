# Dot Matrice wallpaper tools

This repository contains the source renderer for the original dot-grid backgrounds shipped with [Dot Matrice](https://github.com/labrat-0/omarchy-dot-matrice-theme).

With Python 3 and ImageMagick installed, run this from the repository root:

```sh
python3 -I tools/render_backgrounds.py --alpha 0.32
```

The renderer writes 18 PNGs to `backgrounds/` by default. Edit `PALETTE` in the renderer to adjust the colors, or use `--out` to choose an output directory.
