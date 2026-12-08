#!/usr/bin/env python3
"""Generate grid.json / grid.svg / index.html for carma64 (PC WEB)."""
import json, html
from pathlib import Path

ROOT = Path(__file__).parent
PUBLIC = ROOT / "public"
PUBLIC.mkdir(exist_ok=True)

ROWS = [
    ("Y1", "ヤマ", "禁戒"),
    ("Y2", "ニヤマ", "勧戒"),
    ("Y3", "アーサナ", "座法"),
    ("Y4", "プラーナーヤーマ", "調気"),
    ("Y5", "プラティヤーハーラ", "制感"),
    ("Y6", "ダーラナー", "集中"),
    ("Y7", "ディヤーナ", "瞑想"),
    ("Y8", "サマーディ", "三昧"),
]
COLS = [
    ("K1", "音楽・歌"),
    ("K2", "舞踊・身体"),
    ("K3", "文学・言語"),
    ("K4", "造形・装飾"),
    ("K5", "料理・香り"),
    ("K6", "遊戯・社交"),
    ("K7", "生活・家政"),
    ("K8", "愛・身体知"),
]
COLORS = ["#f6c177", "#ebbcba", "#9ccfd8", "#c4a7e7", "#f6c177", "#a6da95", "#eed49f", "#ea9a97"]

cells = []
for ri, (rid, rname, rsub) in enumerate(ROWS):
    for ci, (cid, cname) in enumerate(COLS):
        cells.append({
            "id": f"{rid}x{cid}",
            "coord": f"{rid}×{cid}",
            "row": rid, "row_name": rname, "row_sub": rsub,
            "col": cid, "col_name": cname,
            "name": f"{rname} × {cname}",
            "note": "仮置き。64技芸の正式な列挙と束ね方は今後の検討による。",
            "x": ci, "y": ri,
        })

data = {
    "title": "carma64",
    "subtitle": "ヨガ八支則 × カーマ・スートラ64技芸 — 8×8=64",
    "medium": "PC WEB",
    "rows": [{"id": r[0], "name": r[1], "sub": r[2]} for r in ROWS],
    "cols": [{"id": c[0], "name": c[1]} for c in COLS],
    "cells": cells,
    "note": "列の8分類は64技芸を8つずつ束ねるための仮置きであり、伝統的な分類そのものではない。",
}
(PUBLIC / "grid.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# SVG (A4 landscape-ish viewBox, mandala grid)
W, H = 1240, 900
gx, gy, cw, ch = 210, 130, 118, 82
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
    '<rect width="100%" height="100%" fill="#191724"/>',
    '<text x="620" y="52" text-anchor="middle" font-size="34" fill="#e0def4" font-family="sans-serif" font-weight="bold">carma64</text>',
    '<text x="620" y="86" text-anchor="middle" font-size="17" fill="#908caa" font-family="sans-serif">ヨガ八支則 × カーマ・スートラ64技芸 — 8×8=64</text>',
]
for ci, (cid, cname) in enumerate(COLS):
    x = gx + ci * cw + cw / 2
    parts.append(f'<text x="{x}" y="{gy-14}" text-anchor="middle" font-size="14" fill="#e0def4" font-family="sans-serif">{cid} {html.escape(cname)}</text>')
for ri, (rid, rname, rsub) in enumerate(ROWS):
    y = gy + ri * ch + ch / 2
    parts.append(f'<text x="{gx-14}" y="{y-4}" text-anchor="end" font-size="15" fill="#e0def4" font-family="sans-serif">{rid} {html.escape(rname)}</text>')
    parts.append(f'<text x="{gx-14}" y="{y+16}" text-anchor="end" font-size="12" fill="#908caa" font-family="sans-serif">{html.escape(rsub)}</text>')
    for ci, (cid, cname) in enumerate(COLS):
        x = gx + ci * cw
        yy = gy + ri * ch
        fill = COLORS[(ri + ci) % len(COLORS)]
        parts.append(f'<rect x="{x+3}" y="{yy+3}" width="{cw-6}" height="{ch-6}" rx="10" fill="{fill}" opacity="0.88"/>')
        parts.append(f'<text x="{x+cw/2}" y="{yy+ch/2+5}" text-anchor="middle" font-size="15" fill="#191724" font-family="sans-serif" font-weight="bold">{rid}×{cid}</text>')
parts.append(f'<text x="620" y="{H-24}" text-anchor="middle" font-size="13" fill="#908caa" font-family="sans-serif">列の8分類は仮置き。禁欲と快楽を対立させず、同じ格子の行と列として読む。</text>')
parts.append("</svg>")
(PUBLIC / "grid.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")

# index.html (PC WEB, single screen, data embedded from grid.json generation)
cells_json = json.dumps(data, ensure_ascii=False)
index = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>carma64 — 8×8=64</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin:0; font-family: system-ui, sans-serif; background:#191724; color:#e0def4;
         height:100vh; overflow:hidden; display:flex; flex-direction:column; }}
  header {{ padding:14px 22px 6px; display:flex; align-items:baseline; gap:18px; }}
  h1 {{ margin:0; font-size:30px; }}
  header p {{ margin:0; color:#908caa; }}
  main {{ flex:1; display:grid; grid-template-columns: 1fr 300px; gap:16px; padding:10px 22px 18px; min-height:0; }}
  .grid {{ display:grid; grid-template-columns: 150px repeat(8, 1fr); grid-template-rows: 34px repeat(8, 1fr); gap:6px; min-height:0; }}
  .head, .rowhead {{ display:flex; align-items:center; justify-content:center; font-size:13px; color:#c4a7e7; text-align:center; }}
  .rowhead {{ justify-content:flex-end; text-align:right; padding-right:8px; color:#9ccfd8; }}
  .cell {{ border:0; border-radius:10px; cursor:pointer; font-weight:700; color:#191724; font-size:15px; }}
  .cell:hover, .cell:focus {{ outline:3px solid #e0def4; }}
  aside {{ background:#1f1d2e; border-radius:14px; padding:18px; overflow:auto; }}
  aside h2 {{ margin-top:0; font-size:20px; }}
  .note {{ color:#908caa; font-size:13px; line-height:1.6; }}
  @media print {{ body {{ height:auto; overflow:visible; }} aside {{ display:none; }} main {{ grid-template-columns:1fr; }} }}
</style>
</head>
<body>
<header><h1>carma64</h1><p>ヨガ八支則 × カーマ・スートラ64技芸 — 8×8=64（PC WEB）</p></header>
<main>
  <section class="grid" id="grid" aria-label="8x8 grid"></section>
  <aside id="detail"><h2>升目を選んでください</h2><p class="note">行＝ヨガの八支則、列＝64技芸の8分類（仮置き）。禁欲と快楽を対立させず、同じ格子の行と列として読むための地図。</p></aside>
</main>
<script>
const DATA = {cells_json};
const COLORS = {json.dumps(COLORS)};
const grid = document.getElementById('grid');
const detail = document.getElementById('detail');
grid.appendChild(document.createElement('div'));
for (const c of DATA.cols) {{
  const d = document.createElement('div'); d.className='head'; d.textContent = c.id + ' ' + c.name; grid.appendChild(d);
}}
for (const r of DATA.rows) {{
  const h = document.createElement('div'); h.className='rowhead'; h.textContent = r.id + ' ' + r.name + '（' + r.sub + '）'; grid.appendChild(h);
  for (const cell of DATA.cells.filter(x => x.row === r.id)) {{
    const b = document.createElement('button'); b.className='cell'; b.textContent = cell.coord;
    b.style.background = COLORS[(cell.x + cell.y) % COLORS.length];
    b.onclick = () => {{ detail.innerHTML = '<h2>' + cell.coord + '</h2><p>' + cell.name + '</p><p class="note">' + cell.note + '</p>'; }};
    grid.appendChild(b);
  }}
}}
</script>
</body>
</html>
"""
(PUBLIC / "index.html").write_text(index, encoding="utf-8")
print(f"generated {len(cells)} cells -> public/grid.json, public/grid.svg, public/index.html")
