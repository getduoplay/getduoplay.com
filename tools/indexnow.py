#!/usr/bin/env python3
"""Tells search engines (Bing, Yandex, Seznam, Naver via IndexNow) which pages changed.
Run after a push, once GitHub Pages has published: python3 tools/indexnow.py
Only sends pages whose last-changed date (tools/lastmod.json) is newer than the previous ping."""
import json, re, urllib.request
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
key = next(p.stem for p in SITE.glob('*.txt') if re.fullmatch(r'[0-9a-f]{32}', p.stem))
lm = json.loads((SITE / 'tools' / 'lastmod.json').read_text())
state_f = SITE / 'tools' / 'indexnow-state.json'
sent = json.loads(state_f.read_text()) if state_f.exists() else {}
urls = [f'https://getduoplay.com/{k}' for k, v in lm.items() if sent.get(k) != v['date']]
if not urls:
    print('nothing new to send'); raise SystemExit
body = json.dumps({'host': 'getduoplay.com', 'key': key, 'keyLocation': f'https://getduoplay.com/{key}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
with urllib.request.urlopen(req, timeout=30) as r:
    print('IndexNow:', r.status, f'({len(urls)} pages)')
state_f.write_text(json.dumps({k: v['date'] for k, v in lm.items()}, indent=1, sort_keys=True))
