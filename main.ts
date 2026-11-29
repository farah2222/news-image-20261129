// news-image-20261129: copy the front page drawn by render.py to /output/entry.png.
// Node 22, standard library only, no network. The picture is committed in this
// repository, so both grader runs copy the same bytes. Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { closeSync, copyFileSync, fstatSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const picture = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(picture, join(outDir, 'entry.png'));

// Warn on stderr when the picture is past the gate limits (1 MiB, 1024x1024),
// so a local run shows it before submission. The gate itself decides validity.
for (const problem of gateProblems(picture)) console.error(`gate: ${problem}`);

function gateProblems(file: URL): string[] {
  const fd = openSync(file, 'r');
  try {
    const bytes = fstatSync(fd).size;
    const head = Buffer.alloc(Math.min(bytes, 32));
    readSync(fd, head, 0, head.length, 0);
    const dims = pictureSize(head);
    const found: string[] = [];
    if (bytes > 1048576) found.push(`entry.png is ${bytes} bytes (max 1048576)`);
    if (dims === null) found.push('entry.png is neither a PNG nor a JPEG');
    else if (dims.width > 1024 || dims.height > 1024) {
      found.push(`entry.png is ${dims.width}x${dims.height} pixels (max 1024x1024)`);
    }
    return found;
  } finally {
    closeSync(fd);
  }
}

// A PNG's or JPEG's pixel size from its first bytes, or null when neither.
function pictureSize(b: Buffer): { width: number; height: number } | null {
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && pngSig.every((v, i) => b[i] === v)) {
    return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xd9 || marker === 0xda) return null;
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: b.readUInt16BE(at + 7), height: b.readUInt16BE(at + 5) };
    }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) at += 2;
    else at += 2 + b.readUInt16BE(at + 2);
  }
  return null;
}
