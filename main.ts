// news-image-20261205 entry (Node 22, standard library only, no network).
// The image ships in this repository as entry.png, rendered by make_poster.py.
// This program copies it to /output/entry.png (or $MAKEFUN_OUTPUT_DIR locally).
// The source path is resolved relative to this script's own location, never
// from the process working directory, so the grader may run it from anywhere.

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
const destination = join(outDir, "entry.png");
copyFileSync(source, destination);

// Fail loudly in local runs if the copied file is missing or empty; the
// grader only reads the bytes at the destination either way.
if (statSync(destination).size === 0) {
  throw new Error("entry.png copied as an empty file");
}
