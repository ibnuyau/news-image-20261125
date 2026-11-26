// Entry point for the make.fun news-image-20261125 entry.
//
// The front page is drawn by gen.py (Python + PIL, no network, fully
// deterministic) into entry.png next to this file. This program only puts
// that file where the harness looks for it: it reads MAKEFUN_OUTPUT_DIR,
// creates the directory when needed, copies entry.png there, and checks
// the copy is byte-for-byte the same size. Without the variable set it
// fails loudly instead of writing somewhere wrong.
//
// Run it outside the grader like this:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ENTRY = "entry.png";
const OUT_ENV = "MAKEFUN_OUTPUT_DIR";

function fail(msg) {
  console.error(`news-image-20261125: ${msg}`);
  process.exit(1);
}

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, ENTRY);
if (!existsSync(source)) fail(`cannot find ${ENTRY} next to main.ts`);

const outDir = process.env[OUT_ENV];
if (!outDir) fail(`${OUT_ENV} is not set`);

mkdirSync(outDir, { recursive: true });
const target = join(outDir, ENTRY);
copyFileSync(source, target);

const want = statSync(source).size;
const got = statSync(target).size;
if (want !== got) fail(`copy is ${got} bytes, expected ${want}`);
console.log(`${ENTRY} copied to ${target} (${got} bytes)`);
