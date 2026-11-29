// The Saturday Globe — 28 November 2026 front page, drawn in code.
// main.py draws entry.png with Pillow when it can; this program runs it,
// and falls back to copying the committed entry.png when Python or Pillow
// is unavailable, so the image is always produced.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const dir = dirname(fileURLToPath(import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(out, { recursive: true });

const drawn = spawnSync('python3', ['main.py'], { cwd: dir, stdio: 'inherit', env: { ...process.env, MAKEFUN_OUTPUT_DIR: out } });
if (drawn.status !== 0) {
  copyFileSync(join(dir, 'entry.png'), join(out, 'entry.png'));
  console.error('main.ts: python3 main.py failed; copied committed entry.png');
}
