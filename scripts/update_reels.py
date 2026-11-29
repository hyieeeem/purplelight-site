"""reels.json 내용으로 index.html 의 인스타그램 릴스 영역(REELS:START~END)을 다시 씁니다.
사용법: python3 scripts/update_reels.py
"""
import html, json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "reels.json").read_text(encoding="utf-8"))

def card(a):
    link = html.escape(a["permalink"].rstrip("/") + "/", quote=True)
    profile = f"https://www.instagram.com/{a['username']}/"
    return f'''<div style="display: flex; flex-direction: column; gap: 12px">
<div style="border-radius: 18px; overflow: hidden; background: #FFFFFF; border: 1px solid #E7E0F1">
<iframe src="{link}embed/" title="{html.escape(a['brand'])} 인스타그램 릴스" loading="lazy" scrolling="no" allowtransparency="true" style="display: block; width: 100%; height: 560px; border: 0"></iframe>
</div>
<a href="{profile}" target="_blank" rel="noopener" style="font-size: 13px; font-weight: 700; color: #7542BC; text-decoration: none">{html.escape(a.get('label') or a['brand'])} · @{html.escape(a['username'])} →</a>
<span style="font-size: 16px; font-weight: 700; line-height: 1.45">{html.escape(a['title'])}</span>
</div>'''

block = "<!-- REELS:START -->\n" + "\n".join(card(a) for a in data["accounts"]) + "\n<!-- REELS:END -->"
p = root / "index.html"
s = p.read_text(encoding="utf-8")
s2 = re.sub(r"<!-- REELS:START -->.*?<!-- REELS:END -->", lambda m: block, s, flags=re.S)
if s2 == s and "<!-- REELS:START -->" not in s:
    raise SystemExit("REELS 표시가 index.html 에 없습니다")
p.write_text(s2, encoding="utf-8")
print("updated", len(data["accounts"]), "reels")
