"""Takes the two popup states for the pictures, at double size, from the real popup.html with a stand-in for Chrome's AI: python store/popup_pictures.py"""
import pathlib,re,json
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    for n,av in (('free','downloadable'),('key','downloadable')):
        g=p.chromium.launch().new_page(viewport={'width':330,'height':700},device_scale_factor=2)
        g.add_init_script("window.chrome={storage:{local:{get:(k,f)=>{const r={};return f?f(r):Promise.resolve(r)},set(){},remove(){}},onChanged:{addListener(){}}},runtime:{onMessage:{addListener(){}},sendMessage(){}},tabs:{}};window.LanguageModel={availability:async()=>'%s'}"%av)
        g.goto((R/'popup.html').as_uri()); g.wait_for_timeout(400)
        if n=='key': g.click('#key summary')
        g.wait_for_timeout(200); h=g.evaluate("document.querySelector('.container').getBoundingClientRect().bottom")+10
        g.screenshot(path=str(R/f'store/popup-{n}.png'),clip={'x':0,'y':0,'width':330,'height':h})
