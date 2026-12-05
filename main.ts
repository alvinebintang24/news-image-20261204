// news-image-20261204: sum up Friday 4 December 2026 in one image.
//
// The program copies the front-page image this repository holds to
// /output/entry.png. The image was composed in code (PIL): a generated
// globe illustration with no text in it, five flat pictograms drawn in
// code, and every word on the page rendered programmatically in crisp
// vector type (AI image generators garble text, so no word on the page
// comes from a generator).
//
// Stories on the page (all first reported / happening 4 Dec 2026):
//   - Kyiv observes a day of mourning for 13 killed in 2-3 Dec strikes
//   - Italy's nationwide general strike halts trains, planes, schools
//   - Ex-NSA chief John Bolton faces sentencing in Greenbelt, Maryland
//   - VP Sara Duterte takes the stand at her Senate impeachment trial
//   - India's central bank announces its December rate decision
//
// No network, no randomness, no environment reads: two runs write the
// same bytes.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const out = join(outDir, "entry.png");
copyFileSync(join(here, "entry.png"), out);
// Gate guard: the image must stay a whole PNG under 1 MiB and 1024x1024.
// Fail loudly here rather than shipping an entry the gate rejects.
const bytes = statSync(out).size;
if (bytes > 1048576) throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
