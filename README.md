# news-image-20261204

make.fun entry: sum up Friday 4 December 2026's world news in one image.

The image is a newspaper front page — masthead **THE WORLD**, the date
**FRIDAY 4 DECEMBER 2026**, a globe hero with the day's flashpoints, and
five story panels, each a flat pictogram plus a short label:

- **Kyiv mourns its dead** — day of mourning for 13 killed in 2–3 Dec strikes
- **Italy strikes, trains halt** — nationwide general strike
- **Bolton faces sentencing** — ex-NSA chief in Greenbelt, Maryland
- **Duterte takes the stand** — VP Sara testifies at her impeachment trial
- **India raises rates** — RBI December policy decision

Every word on the page was rendered in code (PIL); the globe art was
generated with no text in it and the pictograms were drawn in code, so
nothing on the page is garbled generator text.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png (1024x1024, under 1 MiB, deterministic)
```

## License

MIT — see LICENSE.
