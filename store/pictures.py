"""Makes the pictures of the store listing: python store/pictures.py  (needs playwright and the Noto fonts)
-> store/pictures/<language>-1..3.png (1280x800), tile.png (440x280), marquee.png (1400x560)"""
import base64, difflib, html, json, pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from texts import C, FREE
EX = json.loads((HERE / "examples.json").read_text())
uri = lambda f: "data:image/png;base64," + base64.b64encode(f.read_bytes()).decode()
ICON, OUT = uri(HERE.parent / "icon128.png"), HERE / "pictures"
OUT.mkdir(exist_ok=True)
KEYS = {"de": ("Strg", "Umschalt"), "fr": ("Ctrl", "Maj"), "es": ("Ctrl", "Mayús")}
CSS = """*{box-sizing:border-box;margin:0}body{font-family:'Noto Sans','Noto Sans Arabic','Noto Sans CJK JP',sans-serif;color:#12304a;background:linear-gradient(135deg,#e2f6fb,#f7fbfd 60%);width:1280px;height:800px;overflow:hidden;padding:56px 70px;position:relative}
.top{display:flex;align-items:center;gap:16px;font-weight:700;font-size:28px;color:#0086a8}.top img{width:54px}
h1{font-size:54px;line-height:1.18;margin:30px 0 34px;font-weight:800;letter-spacing:-.5px}[dir=rtl] h1,:lang(ja) h1{letter-spacing:0}
.card{background:#fff;border-radius:18px;box-shadow:0 10px 34px #0a3a5a22;overflow:hidden}
.cols{display:grid;grid-template-columns:1fr 74px 1fr;align-items:center}.lab{padding:16px 26px;font-weight:700;font-size:21px;color:#fff}.b .lab{background:#6b7b8a}.a .lab{background:#00a9d3}
.txt{padding:28px 30px;font-size:33px;line-height:1.5;min-height:300px}.arr{text-align:center;font-size:46px;color:#00a9d3;font-weight:800}[dir=rtl] .arr{transform:scaleX(-1)}
u{text-decoration:underline wavy #e0342b 2.5px;text-underline-offset:7px}b.n{background:#d4f5df;color:#0b6b33;border-radius:6px;padding:0 4px;font-weight:600}
kbd{font:700 26px 'Noto Sans';background:#fff;border:2px solid #b9cbd6;border-bottom-width:5px;border-radius:10px;padding:8px 18px;display:inline-block}.keys{direction:ltr;text-align:center;margin-top:34px;font-size:26px;color:#5c7284}
li{list-style:none;font-size:31px;line-height:1.35;margin-bottom:26px;display:flex;gap:18px}li:before{content:'✓';color:#fff;background:#18a957;border-radius:50%;min-width:42px;height:42px;text-align:center;line-height:42px;font-size:25px;font-weight:800}
.small{font-size:23px;color:#466073;margin-top:34px;line-height:1.45}"""


def diff(a, b, lang):
    sp = "" if lang == "ja" else " "
    A, B = (list(a), list(b)) if lang == "ja" else (a.split(), b.split())
    x, y = [], []
    for op, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        old, new = html.escape(sp.join(A[i:j])), html.escape(sp.join(B[k:l]))
        if old: x.append(old if op == "equal" else f"<u>{old}</u>")
        if new: y.append(new if op == "equal" else f"<b class=n>{new}</b>")
    return sp.join(x), sp.join(y)


def menu():
    rows = ["Undo|Ctrl+Z", "Cut|Ctrl+X", "Copy|Ctrl+C", "Paste|Ctrl+V", "Select all|Ctrl+A"]
    r = "".join(f"<div class=r><span>{x.split('|')[0]}</span><i>{x.split('|')[1]}</i></div>" for x in rows)
    return f"""<div class="card m" dir=ltr>{r}<hr><div class="r on"><span><img src="{ICON}">Proofread with HashChrome</span></div></div>
<style>.m{{width:520px;padding:14px 0;font:24px 'Noto Sans';color:#223}}.r{{display:flex;justify-content:space-between;padding:11px 28px}}.r i{{font-style:normal;color:#8895a0}}.r:not(.on){{color:#8a949c}}hr{{border:0;border-top:1px solid #dde5ea;margin:10px 0}}.on{{background:#d9f3fa;font-weight:700}}.on img{{width:32px;vertical-align:-7px;margin-right:14px}}</style>"""


def page(lang, body):
    return f"<!doctype html><html lang={lang} dir={'rtl' if lang == 'ar' else 'ltr'}><meta charset=utf-8><style>{CSS}</style><body><div class=top><img src='{ICON}'>HashChrome</div>{body}"


with sync_playwright() as p:
    g = p.chromium.launch().new_page(viewport={"width": 1280, "height": 800})

    def shot(content, name, w=1280, h=800):
        g.set_viewport_size({"width": w, "height": h})
        g.set_content(content)
        g.wait_for_timeout(120)
        over = g.evaluate("[...document.querySelectorAll('h1,.txt,li,.small,.keys,.m')].filter(e => { const r = e.getBoundingClientRect(); return r.bottom > innerHeight - 12 || r.right > innerWidth - 10 || r.left < 10 }).length")
        if over: print("DOES NOT FIT:", name)
        g.screenshot(path=str(OUT / name), type="png")
    # the real popup, in the state of the first use (with a key: opened key part)
    popup = {n: uri(HERE / f"popup-{n}.png") for n in ("free", "key")}
    for lang, (one, two, three) in C.items():
        a, b = diff(*EX[lang], lang)
        ctrl, shift = KEYS.get(lang, ("Ctrl", "Shift"))
        shot(page(lang, f"<h1>{one[0]}</h1><div class=cols><div class='card b'><div class=lab>{one[1]}</div><div class=txt>{a}</div></div><div class=arr>➜</div><div class='card a'><div class=lab>{one[2]}</div><div class=txt>{b}</div></div></div><div class=keys><kbd>{ctrl}</kbd> + <kbd>{shift}</kbd> + <kbd>K</kbd></div>"), f"{lang}-1.png")
        pic = popup["free" if lang in FREE else "key"]
        shot(page(lang, f"<div style='display:grid;grid-template-columns:1fr 400px;gap:50px;align-items:start'><div><h1>{two[0]}</h1><ul style='padding:0'>{''.join(f'<li><span>{x}</span></li>' for x in two[1])}</ul><div class=small>{two[2]}</div></div><img class=card style='width:400px;margin-top:34px' src='{pic}'></div>"), f"{lang}-2.png")
        shot(page(lang, f"<div style='display:grid;grid-template-columns:1fr 520px;gap:60px;align-items:center;margin-top:60px'><div><h1>{three[0]}</h1><div class=small style='font-size:30px'>{three[1]}</div></div>{menu()}</div>"), f"{lang}-3.png")
    tile = lambda s, sub: f"<!doctype html><meta charset=utf-8><style>{CSS}body{{width:auto;height:100vh;padding:0;display:flex;align-items:center;justify-content:center;gap:{22*s}px}}</style><img src='{ICON}' style='width:{96*s}px'><div><div style='font-size:{38*s}px;font-weight:800;color:#0086a8'>HashChrome</div><div style='font-size:{19*s}px;font-weight:600;margin-top:{4*s}px'>{sub}</div></div>"
    shot(tile(1, "Fix your writing<br>with one shortcut"), "tile.png", 440, 280)
    shot(tile(2.1, "Fix your writing with one shortcut"), "marquee.png", 1400, 560)
