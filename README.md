# Oriel landing page

This repository is the source of the landing page for [Oriel](https://github.com/orielphp/oriel), a server driven UI framework for Laravel. It is one static page, built with the Python standard library, and it lives at https://orielphp.github.io/.

## Build

Run this from the root of the repository. It needs Python 3.9 or newer and takes no arguments.

```sh
python3 src/build.py
```

The command writes the complete site into `dist/` and creates that folder when it is missing. Edit the files in `src/` and build again. Never edit `dist/` by hand.

## Preview

Build the site, run this and open http://localhost:8000/ in a browser.

```sh
python3 -m http.server 8000 --directory dist
```

## Deploy

Pushing to `main` builds the site and deploys it. The `dist/` folder is not committed.

## Change the address

The public address is the `SITE` constant at the top of `src/build.py`. Every absolute link to the site itself comes from it. Keep the closing slash, then build again. All other links to files and sections are relative, so the page also works from a sub path.

## Files

- `src/page.html` is the page text and markup.
- `src/site.css` and `src/art.css` are the styles, and the build joins them into one file.
- `src/beaver.py` draws the beaver, and `src/build.py` draws the ponds, the logs and the trees.
- `src/static/` is copied into `dist/` as it is. It holds the script, the icons and the social preview image.

## Social preview image

Link previews show `src/static/social.png`, which is a picture of `src/social.html`. After a change, build the site first because the picture borrows its styles. Then run this from the root of the repository with any Chromium browser in place of `chromium`, and build once more to copy the new picture into `dist/`.

```sh
chromium --headless --hide-scrollbars --window-size=1200,630 --virtual-time-budget=5000 --screenshot="$PWD/src/static/social.png" "file://$PWD/src/social.html"
```
