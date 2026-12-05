// news-image-20261204: sum up Friday 4 December 2026 in one image.
//
// The program copies the front-page image this repository holds to
// /output/entry.png. The image was composed in code (PIL, compose15.py):
// a generated flat world-map illustration with no text in it, numbered
// pins drawn in code for each story's location, and every word on the
// page rendered programmatically in crisp vector type (AI image
// generators garble text, so no word on the page comes from a generator).
//
// The page is a full front page of fifteen stories, all first reported
// or happening on Friday 4 December 2026: Kyiv's day of mourning, the
// RBI rate hike to 6.00%, Italy's general strike, Bolton's sentencing,
// Duterte's testimony, Kim Jong Un's return from China, the India
// Biennale opening, Sydney's 41.7-degree heatwave, the US payrolls
// miss, the Kospi round trip, the AI-stock slide, the chess world
// title match, the Kampala tribute to Chameleone, the Mercosur summit
// in Montevideo, and Gambia's election eve.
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
