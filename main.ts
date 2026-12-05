// news-image-20261205 entry: copy entry.png (next to this script) into the output dir.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const dst = join(outDir, "entry.png");

if (!existsSync(src)) {
  console.error(`entry.png not found next to script: ${src}`);
  process.exit(1);
}
const size = statSync(src).size;
if (size > 1048576) {
  console.error(`entry.png too large: ${size} bytes > 1048576`);
  process.exit(1);
}
const magic = readFileSync(src).subarray(0, 8);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!magic.equals(pngMagic)) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
console.log(`copied ${src} -> ${dst} (${size} bytes)`);
