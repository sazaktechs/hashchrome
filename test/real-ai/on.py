import time
from playwright.sync_api import sync_playwright
import os; S=os.environ.get('DIR','/tmp/hashchrome-ai')
with sync_playwright() as p:
    c=p.chromium.connect_over_cdp('http://127.0.0.1:9333').contexts[0]; c.set_default_timeout(8000)
    g=c.new_page(); g.goto('chrome://settings/ai'); time.sleep(2); g.get_by_text('On-device AI',exact=True).first.click(); time.sleep(1)
    print(g.url); t=g.locator('#onDeviceAiToggle'); t.locator('#control').click(); time.sleep(2); g.screenshot(path=S+'/setting.png'); d=g.locator('cr-dialog[open] .action-button, dialog[open] .action-button'); print('dialogs',d.count()); time.sleep(1); print('on:',t.evaluate('e=>e.checked')); g.screenshot(path=S+'/setting.png'); g.close()
    h=c.new_page(); h.goto('https://example.com')
    O="{expectedInputs:[{type:'text',languages:['en','de','es','fr','ja']}],expectedOutputs:[{type:'text',languages:['en','de','es','fr','ja']}]}"
    print(h.evaluate(f"()=>LanguageModel.availability({O})"))
    h.evaluate(f"()=>{{window.log=[];document.body.addEventListener('click',()=>{{LanguageModel.create({{...{O},monitor(m){{m.addEventListener('downloadprogress',e=>log.push(e.loaded))}}}}).then(s=>{{window.s=s;log.push('ready')}},e=>log.push(String(e)))}})}}")
    h.mouse.click(200,200); time.sleep(10); print(h.evaluate('[log.length,...log.slice(-3)]'))
