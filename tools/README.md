# Preview image generator

Makes the 1200x630 social preview images in `/og` (used by og:image and twitter:image).

```
cd /tmp && npm install @fontsource/montserrat @fontsource/jetbrains-mono
echo '[{"slug":"insights-example","eyebrow":"Custom software and MVPs","title":"Your article title"}]' > jobs.json
python3 /path/to/brolgo-site/tools/make_og.py /tmp/node_modules /path/to/brolgo-site/og jobs.json
```

`slug` is the page file name without `.html`. Wrap words in `<em>` to colour them red. Needs Python Playwright and Pillow.

# Illustrated scenes for articles

`tools/scenes.py` draws flat scenes with people (1440x960). They were the card pictures on /insights before photos replaced them; only use it if a photo can't be found. New articles don't have pictures in the body. Add a scene function, list it in `SCENES`, then run it with the scene name.

```
python3 tools/scenes.py /tmp/node_modules img scene-name
```

# Card photos on /insights

Every card on /insights has one Unsplash photo. Articles themselves have no pictures.

1. Pick a photo that shows the topic at a glance (a snail for a slow app, moving boxes for leaving Lovable), in warm natural colours. Not a generic laptop shot, no watermarks, and not one already in `card-photos.md`.
2. Only free photos: the image address starts with `images.unsplash.com/photo-`. Never `plus.unsplash.com` (Unsplash+).
3. Never suggest that people in a photo are clients or the Brolgo team.
4. Download `https://images.unsplash.com/photo-<id>?fm=jpg&q=90&w=1200&h=800&fit=crop`, save it as `img/cards/<slug without insights->.webp` (1200x800, quality 78).
5. Add the photographer and photo page to `card-photos.md`.
