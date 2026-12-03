// news-image-20261203: copy the pre-rendered front page to the output dir.
// The image is drawn by render.py (PIL) from real news of Thursday,
// 3 December 2026; this program only places the finished PNG where the
// judge expects it: $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
// It verifies the copy landed byte-for-byte before exiting.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);
const a = readFileSync(src);
const b = readFileSync(dst);
if (!a.equals(b)) throw new Error("copy mismatch: entry.png did not land intact");
console.log(`wrote entry.png (${a.length} bytes) to ${outDir}`);
