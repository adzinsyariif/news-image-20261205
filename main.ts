import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024; // 1 MiB

const scriptDir = dirname(fileURLToPath(import.meta.url));
const source = join(scriptDir, "entry.png");

if (!existsSync(source)) {
  throw new Error(`entry.png not found next to script: ${source}`);
}

const size = statSync(source).size;
if (size <= 0 || size > MAX_BYTES) {
  throw new Error(`entry.png size sanity check failed: ${size} bytes (allowed 1..${MAX_BYTES})`);
}

const head = readFileSync(source).subarray(0, 8);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((b, i) => head[i] === b)) {
  throw new Error("entry.png is not a PNG file");
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
copyFileSync(source, dest);

const outSize = statSync(dest).size;
if (outSize !== size) {
  throw new Error(`copy size mismatch: source ${size} bytes, output ${outSize} bytes`);
}

console.log(`copied entry.png (${size} bytes) -> ${dest}`);
