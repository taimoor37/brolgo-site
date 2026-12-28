# Preview image generator

Makes the 1200x630 social preview images in `/og` (used by og:image and twitter:image).

```
cd /tmp && npm install @fontsource/montserrat @fontsource/jetbrains-mono
echo '[{"slug":"insights-example","eyebrow":"Custom software and MVPs","title":"Your article title"}]' > jobs.json
python3 /path/to/brolgo-site/tools/make_og.py /tmp/node_modules /path/to/brolgo-site/og jobs.json
```

`slug` is the page file name without `.html`. Wrap words in `<em>` to colour them red. Needs Python Playwright and Pillow.

# Illustrated scenes for articles

`tools/scenes.py` draws the card pictures on /insights, one per article (flat scenes with people, 1440x960). New articles don't have pictures in the body. Add a scene function, list it in `SCENES`, then run it with the scene name.

```
python3 tools/scenes.py /tmp/node_modules img scene-name
```
