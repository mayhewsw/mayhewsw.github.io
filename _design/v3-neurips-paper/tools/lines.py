"""lines.py FILE.html WIDTH : measure every text line in submission mode and bake NeurIPS line numbers into .lns"""
import sys, json, asyncio, re
from playwright.async_api import async_playwright
path, width = sys.argv[1], int(sys.argv[2])
JS = r"""
() => {
  const EXC = '.title-box, .abstract > h2, figure, .footnotes, .notice, .pageno, .lns, .card';
  const out = [];
  for (const paper of document.querySelectorAll('.paper')) {
    const top0 = paper.getBoundingClientRect().top;
    const w = document.createTreeWalker(paper, NodeFilter.SHOW_TEXT);
    const bases = [];
    let n;
    while ((n = w.nextNode())) {
      if (!n.textContent.trim()) continue;
      const el = n.parentElement;
      if (el.closest(EXC)) continue;
      const fs = parseFloat(getComputedStyle(el).fontSize);
      const r = document.createRange(); r.selectNodeContents(n);
      for (const rc of r.getClientRects()) {
        if (rc.width < 1 || rc.height < 1) continue;
        bases.push({b: rc.bottom - 0.216 * fs - top0, fs});
      }
    }
    bases.sort((a, b) => a.b - b.b);
    const lines = [];
    for (const x of bases) {
      const last = lines[lines.length - 1];
      if (last && x.b - last.b < 6) { if (x.fs > last.fs) { last.b = x.b; last.fs = x.fs; } }
      else lines.push({...x});
    }
    out.push(lines.map(l => Math.round(l.b * 10) / 10));
  }
  return out;
}
"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": width, "height": 900})
        await pg.goto("file://" + path, wait_until="networkidle")
        await pg.evaluate("document.fonts.ready")
        await pg.click("label[for=m-sub]")
        await pg.wait_for_timeout(200)
        res = await pg.evaluate(JS)
        fsn = await pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.lns')).fontSize) || 0")
        await b.close()
    return res
res = asyncio.run(main())
h = open(path).read()
pt = 1.6 if "--pt:1.6px}" in h else 1.7
fsn = 6 * pt
k = 1
parts = h.split('<div class="lns" aria-hidden="true"></div>')
assert len(parts) == len(res) + 1, (len(parts), len(res))
outh = parts[0]
for i, lines in enumerate(res):
    spans = []
    for y in lines:
        spans.append(f'<span style="top:{y - 0.8465 * fsn:.1f}px">{k}</span>'); k += 1
    outh += '<div class="lns" aria-hidden="true">' + "".join(spans) + "</div>" + parts[i + 1]
open(path, "w").write(outh)
print(path, "lines:", k - 1, [len(l) for l in res])
