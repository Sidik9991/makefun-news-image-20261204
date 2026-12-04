// main.ts — news-image-20261204 entrypoint (Node 22, standard library only).
// The image is drawn by render04.py into entry.png beside this file.
// This program only validates that PNG and copies it byte-for-byte to
// MAKEFUN_OUTPUT_DIR (default /output), so both grader runs emit identical bytes.
// Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const OUT = join(OUT_DIR, "entry.png");

const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function fail(msg: string): never {
  throw new Error(`entry.png invalid: ${msg}`);
}

const buf = readFileSync(SRC);
if (buf.length < 33) fail("too short for a PNG");
if (!buf.subarray(0, 8).equals(PNG_SIG)) fail("bad PNG signature");
if (buf.toString("ascii", 12, 16) !== "IHDR") fail("first chunk is not IHDR");
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width !== 1024 || height !== 1024) fail(`dimensions ${width}x${height}, expected 1024x1024`);
if (buf.length > 1048576) fail(`size ${buf.length} exceeds 1 MiB`);
if (buf.toString("ascii", buf.length - 8, buf.length - 4) !== "IEND") fail("missing IEND tail");

mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(OUT, buf);
