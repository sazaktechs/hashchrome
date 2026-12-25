"""Loads the real extension into Chromium and proofreads in different fields, with a key and without one.
No real request leaves the browser. Chrome's AI model is a stand-in: most test machines cannot run it.
usage: python test/extension.py [folder for pictures of the popup]   (needs playwright)"""
import json, pathlib, shutil, sys, tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = """<input id=t value="helo wrld"><textarea id=a>helo wrld</textarea><input id=e type=email value="a@b.c">
<input id=p type=password value="secret1"><input id=shown type=text autocomplete="current-password" value="secret2">
<input id=named type=text name="user_password" value="secret3"><div id=c contenteditable>helo wrld</div>
<div id=clink contenteditable>see this <a href="#">link</a></div><div id=cp contenteditable><div>on</div><div>twoo</div></div><textarea id=ru>Превет, как дила?</textarea><textarea id=tr>yarın saat kaçta geliyon</textarea><textarea id=name>Yesterday I meet with Işık Şahin and we was talking about the new project</textarea><textarea id=name2>Hi Işık, how is you?</textarea><textarea id=empty>  </textarea>"""
READ, NEVER = ["t", "a", "e", "c"], ["p", "shown", "named"]
FAKE = """status => { self.asked = []; self.LanguageModel = { status,
  availability: async (o) => { self.options = JSON.stringify(o); return LanguageModel.status },
  create: async (o) => {
    if (o.monitor) { const t = new EventTarget(); o.monitor(t); for (const x of [0.3, 0.6]) { t.dispatchEvent(Object.assign(new Event('downloadprogress'), { loaded: x })); await new Promise(r => setTimeout(r, 400)) }
      if (LanguageModel.broken) throw new Error('disk'); LanguageModel.status = 'available' }
    return { destroy() { self.destroyed = (self.destroyed || 0) + 1 },
      prompt: async (x) => { self.asked.push(x); if (LanguageModel.error) throw Object.assign(new Error('x'), { name: LanguageModel.error }); if (LanguageModel.wait) await new Promise(r => setTimeout(r, LanguageModel.wait)); return JSON.stringify({ corrected: LanguageModel.answer ?? 'hello world' }) } } } } }"""
bad = []


def check(what, ok, more=""):
    print("ok   " if ok else "WRONG", what, more if not ok else "")
    if not ok:
        bad.append(what)


with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
    ext = pathlib.Path(tmp, "ext")
    shutil.copytree(ROOT, ext, ignore=shutil.ignore_patterns(".git", "test"))
    manifest = json.loads((ext / "manifest.json").read_text())
    manifest["host_permissions"] = ["<all_urls>"]  # only here: without a real key press the browser gives no access to the tab
    (ext / "manifest.json").write_text(json.dumps(manifest))
    c = p.chromium.launch_persistent_context(f"{tmp}/profile", headless=True, channel="chromium",
                                             args=[f"--disable-extensions-except={ext}", f"--load-extension={ext}"])
    sent, broken = [], []

    def answer(route):
        sent.append(route.request.url + (route.request.post_data or ""))
        text = {"choices": [{"message": {"content": "hello world"}}], "candidates": [{"content": {"parts": [{"text": "hello world"}]}}]}
        route.fulfill(json={"error": {}} if broken else text,
                      headers={"access-control-allow-origin": "*", "access-control-allow-headers": "*"})
    c.route("https://api.openai.com/**", answer)
    c.route("https://generativelanguage.googleapis.com/**", answer)
    c.route("https://example.test/**", lambda r: r.fulfill(body=PAGE, content_type="text/html; charset=utf-8"))
    worker = c.service_workers[0] if c.service_workers else c.wait_for_event("serviceworker")
    c.wait_for_event("page", timeout=5000) if not any("popup.html" in x.url for x in c.pages) else None
    check("the setup opens after the installation", any("popup.html" in x.url for x in c.pages))
    worker.evaluate("() => { self.opened = 0; chrome.action.openPopup = async () => { opened++ } }")  # the message stays in the storage, where the test reads it

    def proofread(field, select=True):
        """returns (value after, message for the popup, spinner still there)"""
        page = c.new_page()
        page.goto("https://example.test/")
        page.bring_to_front()
        page.focus("#" + field)
        if select:
            page.evaluate("id => { const e = document.getElementById(id); if (id === 'c') getSelection().selectAllChildren(e); else if (e.type !== 'email') e.select() }", field)
        worker.evaluate("() => chrome.storage.local.remove('popupMessage')")
        worker.evaluate("() => execute()")
        page.wait_for_timeout(350)
        value = page.evaluate("id => { const e = document.getElementById(id); return e.value ?? e.textContent }", field)
        spinner = page.locator("#page-spinner").count()
        page.close()
        return value, worker.evaluate("async () => (await chrome.storage.local.get('popupMessage')).popupMessage || ''"), spinner

    # with a key: OpenAI and Gemini (Gemini keys contain - and _)
    for kind, key, host in (("OpenAI", "sk-proj-" + "a" * 40, "api.openai.com"), ("Gemini", "AIza-b_" + "b" * 32, "generativelanguage")):
        worker.evaluate("k => chrome.storage.local.set({ apiKey: btoa(k) })", key)
        for field in READ + NEVER:
            before = len(sent)
            value, message, spinner = proofread(field)
            was = len(sent) > before and host in sent[-1]
            ok = was and (value == "hello world" or field == "e") if field in READ else not was and value.startswith("secret") and "password" in message
            check(f"{kind} {field}", ok and not spinner, (value, message, spinner))
        value, _, _ = proofread("a", select=False)
        check(f"{kind} without a selection: the whole text is replaced", value == "hello world", value)
        broken.append(1)
        value, message, spinner = proofread("a")
        check(f"{kind} error: text untouched, message", value == "helo wrld" and "API key status" in message and not spinner, (value, message))
        broken.clear()

    # without a key: the model in Chrome
    worker.evaluate("() => chrome.storage.local.remove('apiKey')")
    before = len(sent)
    for status in ("unavailable", "downloadable", "downloading"):
        worker.evaluate(FAKE, status)
        opened = worker.evaluate("opened")
        value, message, spinner = proofread("a")
        check(f"free, {status}: text untouched, the popup opens", value == "helo wrld" and not message and worker.evaluate("opened") == opened + 1 and not spinner, (value, message))
    worker.evaluate(FAKE, "available")
    for field in READ + NEVER:
        asked = worker.evaluate("asked.length")
        value, message, spinner = proofread(field)
        was = worker.evaluate("asked.length") > asked
        ok = was and (value == "hello world" or field == "e") if field in READ else not was and value.startswith("secret")
        check(f"free {field}", ok and not spinner, (value, message, spinner))
    asked = worker.evaluate("asked.length")
    for field in ("ru", "tr"):
        value, message, spinner = proofread(field)
        check(f"free, {field}: not sent to the model", worker.evaluate("asked.length") == asked)
        check(f"free, other language ({field}): text untouched, message", "hello" not in value and "Other languages need an API key" in message and not spinner, (value, message))
    for field in ("name", "name2"):
        value, message, spinner = proofread(field)
        check(f"free: English with a Turkish name is corrected ({field})", value == "hello world" and not message, (value, message))
    asked = worker.evaluate("asked.length")
    value, message, spinner = proofread("empty")
    check("empty field: nothing happens", value == "  " and not message and not spinner)
    check("empty field: not sent to the model", worker.evaluate("asked.length") == asked)
    for name, words in (("QuotaExceededError", "too long"), ("UnknownError", "try again")):
        worker.evaluate("n => { LanguageModel.error = n }", name)
        value, message, spinner = proofread("a")
        check(f"free, {name}: text untouched, message", value == "helo wrld" and words in message and not spinner, (value, message))
    worker.evaluate("() => { LanguageModel.error = null }")

    # the answer takes seconds: what the user does meanwhile
    def meanwhile(name, field, do, expect, answer="hello world", select=True, words=""):
        worker.evaluate("a => { LanguageModel.wait = 500; LanguageModel.answer = a }", answer)
        worker.evaluate("() => chrome.storage.local.remove('popupMessage')")
        page = c.new_page()
        page.goto("https://example.test/")
        page.focus("#" + field)
        if select:
            page.evaluate("id => { const e = document.getElementById(id); id[0] === 'c' ? getSelection().selectAllChildren(e) : e.select() }", field)
        worker.evaluate("() => { execute() }")
        page.wait_for_timeout(250)
        do(page)
        page.wait_for_timeout(900)
        value = page.evaluate("[...document.querySelectorAll('input,textarea,div[contenteditable]')].map(e => e.id + '=' + (e.value ?? e.innerText))")
        message = worker.evaluate("async () => (await chrome.storage.local.get('popupMessage')).popupMessage || ''")
        check(name, all(x in value for x in expect) and words in message and bool(words) == bool(message), (value, message))
        page.close()
    changed = "changed in the meantime"
    nothing = lambda page: None
    meanwhile("clicked into another field: the answer goes to the right one", "a", lambda p: p.focus("#p"), ["a=hello world", "p=secret1"])
    meanwhile("the same in a rich text", "c", lambda p: p.focus("#t"), ["c=hello world", "t=helo wrld"])
    meanwhile("wrote on meanwhile: nothing is inserted", "a", lambda p: p.fill("#a", "new text"), ["a=new text"], words=changed)
    meanwhile("message was sent meanwhile: nothing is inserted", "c", lambda p: p.evaluate("document.getElementById('c').textContent = ''"), ["c="], words=changed)
    asked = worker.evaluate("asked.length")
    meanwhile("pressed twice: corrected once", "a", lambda p: worker.evaluate("() => { execute() }"), ["a=hello world"])
    check("pressed twice: asked once", worker.evaluate("asked.length") == asked + 1)
    meanwhile("empty answer: the text stays", "a", nothing, ["a=helo wrld"], answer=" ", words="did not work")
    meanwhile("no mistakes: the text stays", "a", nothing, ["a=helo wrld"], answer="helo wrld")
    meanwhile("rich text with a link and nothing marked: asks to mark", "clink", nothing, ["clink=see this link"], select=False, words="Mark the text")
    meanwhile("paragraphs are kept", "cp", nothing, ["cp=one\ntwo"], answer="one\ntwo", select=False)
    check("paragraphs are sent as lines", "on\ntwoo" in worker.evaluate("asked[asked.length - 1]"), worker.evaluate("asked[asked.length - 1]"))

    def undo(page):
        page.wait_for_timeout(600)
        page.keyboard.press("Control+z")
    meanwhile("Ctrl+Z takes it back", "a", undo, ["a=helo wrld"])
    meanwhile("Ctrl+Z in a rich text", "c", undo, ["c=helo wrld"])
    worker.evaluate("() => { LanguageModel.wait = 0; LanguageModel.answer = null }")
    check("every session is closed", worker.evaluate("destroyed") == len(worker.evaluate("asked")))
    check("without a key nothing goes to the internet", len(sent) == before)
    check("no password left the page", not any("secret" in x for x in sent + worker.evaluate("asked")))

    # the popup
    pictures = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
    background_options = worker.evaluate("async () => { await builtInStatus(); return options }")

    def popup(status, name, key=None):
        worker.evaluate("k => k ? chrome.storage.local.set({ apiKey: btoa(k), isApiKey: true }) : chrome.storage.local.remove(['apiKey', 'isApiKey'])", key)
        page = c.new_page()
        page.set_viewport_size({"width": 330, "height": 600})
        page.add_init_script(f"({FAKE})({json.dumps(status)})")
        page.goto(worker.url.replace("background.js", "popup.html"))
        page.wait_for_timeout(250)
        if pictures:
            page.screenshot(path=str(pictures / f"popup-{name}.png"), full_page=True)
        return page, page.inner_text("#free")

    page, text = popup("unavailable", "not-here")
    check("popup: says how to turn it on or to use a key", "Use on-device AI" in text and "too weak" in text and page.is_visible("#freeSetting") and not page.is_visible("#useFree"), text)
    page, text = popup("available", "ready")
    check("popup: the key is hidden", not page.is_visible("#apiKeyInput") and page.is_visible("#key summary"))
    check("popup: ready", "Ready!" in text and "+ Shift + K" in text and not page.is_visible("#useFree") and not page.is_visible("#freeSetting"), text)
    check("popup and background ask for the same model", page.evaluate("options") == background_options)
    page, text = popup("downloading", "downloading")
    check("popup: a download that is already running", "Downloading… This" in text and page.is_visible("#freeProgress") and not page.is_visible("#useFree"), text)
    page.evaluate("LanguageModel.status = 'available'")
    page.wait_for_timeout(2300)
    check("popup: notices the end of it", "Ready!" in page.inner_text("#free"), page.inner_text("#free"))
    page, text = popup("available", "own-key", "sk-proj-" + "a" * 40)
    check("popup: says that the own key is used", "with your API key" in text and page.is_visible("#removeApiKey"), text)
    page, text = popup("downloadable", "download")
    page.click("#useFree")
    page.wait_for_timeout(200)
    check("popup: shows the download", page.is_visible("#freeProgress") and page.evaluate("freeProgress.value") > 0)
    page.wait_for_timeout(1100)
    check("popup: ready after the download", "Ready!" in page.inner_text("#free") and not page.is_visible("#freeProgress"), page.inner_text("#free"))
    page, text = popup("downloadable", "download")
    page.evaluate("LanguageModel.broken = true")
    page.click("#useFree")
    page.wait_for_timeout(1100)
    check("popup: a failed download can be tried again", "did not work" in page.inner_text("#free") and page.is_visible("#useFree"), page.inner_text("#free"))
    page.click("#key summary")
    page.fill("#apiKeyInput", "AIza-b_" + "b" * 32)
    page.click("#saveApiKey")
    page.wait_for_timeout(300)
    check("popup: a Gemini key with - and _ is saved", "saved successfully" in page.inner_text("#message"), page.inner_text("#message"))
    c.close()
raise SystemExit(f"FAILED {bad}" if bad else print("ALL OK"))
