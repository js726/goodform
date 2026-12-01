// Render the video frames with headless Chromium and encode them with ffmpeg.
//
//   node render.js <build_dir> stills            -> one PNG per shot (for checking)
//   node render.js <build_dir> video [workers]   -> <build_dir>/saying-yes-safely.mp4
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { spawn, execFileSync } = require('child_process');

const build = path.resolve(process.argv[2]);
const mode = process.argv[3] || 'stills';
const workers = parseInt(process.argv[4] || '4', 10);
const TL = JSON.parse(fs.readFileSync(path.join(build, 'timeline.json'), 'utf8'));
const page_url = 'file://' + path.join(__dirname, 'scenes.html');

async function openPage(browser) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto(page_url);
  await page.evaluate(tl => window.setTimeline(tl), TL);
  return page;
}

async function stills(browser) {
  const page = await openPage(browser);
  const dir = path.join(build, 'stills'); fs.mkdirSync(dir, { recursive: true });
  for (const [i, s] of TL.shots.entries()) {
    const t = s.start + (s.end - s.start) * 0.75;
    await page.evaluate(f => window.renderFrame(f), Math.floor(t * TL.fps));
    await page.screenshot({ path: path.join(dir, `${String(i).padStart(2, '0')}_${s.scene}.png`) });
  }
}

async function chunk(browser, from, to, out) {
  const page = await openPage(browser);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(TL.fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', out]);
  for (let f = from; f < to; f++) {
    await page.evaluate(n => window.renderFrame(n), f);
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - from) % 300 === 0) console.log(`${out}: ${f - from}/${to - from}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
}

(async () => {
  const browser = await chromium.launch();
  if (mode === 'stills') { await stills(browser); await browser.close(); return; }
  const total = Math.ceil(TL.duration * TL.fps);
  const per = Math.ceil(total / workers);
  const parts = [];
  for (let w = 0; w < workers; w++) parts.push(path.join(build, `part${w}.mp4`));
  await Promise.all(parts.map((p, w) => chunk(browser, w * per, Math.min(total, (w + 1) * per), p)));
  await browser.close();
  fs.writeFileSync(path.join(build, 'parts.txt'), parts.map(p => `file '${p}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(build, 'parts.txt'),
    '-i', path.join(build, 'audio.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart',
    path.join(build, 'saying-yes-safely.mp4')]);
  console.log('done');
})();
