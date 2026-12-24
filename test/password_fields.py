"""Loads the real extension into Chromium and presses "proofread" in different fields. No real request leaves the browser.
usage: python test/password_fields.py   (needs playwright)"""
import json, pathlib, shutil, tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = """<input id=t value="helo wrld"><textarea id=a>helo wrld</textarea><input id=e type=email value="a@b.c">
<input id=p type=password value="secret1"><input id=shown type=text autocomplete="current-password" value="secret2">
<input id=named type=text name="user_password" value="secret3"><div id=c contenteditable>helo wrld</div>"""
READ, NEVER = ["t", "a", "e", "c"], ["p", "shown", "named"]

with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
    ext = pathlib.Path(tmp, "ext")
    shutil.copytree(ROOT, ext, ignore=shutil.ignore_patterns(".git", "test"))
    manifest = json.loads((ext / "manifest.json").read_text())
    manifest["host_permissions"] = ["<all_urls>"]  # only here: without a real key press the browser gives no access to the tab
    (ext / "manifest.json").write_text(json.dumps(manifest))
    c = p.chromium.launch_persistent_context(f"{tmp}/profile", headless=True, channel="chromium",
                                             args=[f"--disable-extensions-except={ext}", f"--load-extension={ext}"])
    sent, bad = [], []
    for kind, key in (("OpenAI", "sk-proj-" + "a" * 40), ("Gemini", "AIza" + "b" * 35)):
        def answer(route):
            sent.append(route.request.post_data)
            text = "hello world"
            route.fulfill(json={"choices": [{"message": {"content": text}}], "candidates": [{"content": {"parts": [{"text": text}]}}]},
                          headers={"access-control-allow-origin": "*", "access-control-allow-headers": "*"})
        c.unroute_all()
        c.route("https://api.openai.com/**", answer)
        c.route("https://generativelanguage.googleapis.com/**", answer)
        c.route("https://example.test/**", lambda r: r.fulfill(body=PAGE, content_type="text/html"))
        worker = c.service_workers[0] if c.service_workers else c.wait_for_event("serviceworker")
        worker.evaluate("k => { storedVariable = k; return chrome.storage.local.set({ apiKey: btoa(k) }) }", key)
        for field in READ + NEVER:
            page = c.new_page()
            page.goto("https://example.test/")
            page.bring_to_front()
            page.focus("#" + field)
            page.evaluate("id => { const e = document.getElementById(id); if (id === 'c') getSelection().selectAllChildren(e); else if (e.type !== 'email') e.select() }", field)
            before = len(sent)
            worker.evaluate("execute()")
            page.wait_for_timeout(900)
            was_sent, value = len(sent) > before, page.evaluate("id => { const e = document.getElementById(id); return e.value ?? e.textContent }", field)
            ok = was_sent == (field in READ) and (field in READ or value.startswith("secret"))
            print(kind, field, "sent" if was_sent else "not sent", repr(value), "ok" if ok else "WRONG")
            if not ok:
                bad.append((kind, field))
            page.close()
    if any("secret" in (x or "") for x in sent):
        bad.append("a password left the browser")
    c.close()
raise SystemExit(f"FAILED {bad}" if bad else print("ALL OK"))
