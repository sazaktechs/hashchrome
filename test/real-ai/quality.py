import json,re,sys,time
from playwright.sync_api import sync_playwright
import os; S=os.environ.get('DIR','/tmp/hashchrome-ai')
src=open(os.path.dirname(os.path.abspath(__file__))+'/../../background.js').read()
a=src.index('const BUILT_IN_LANGUAGES'); b=src.index('function showSpinner()')
T=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/texts.json'))
with sync_playwright() as p:
    c=p.chromium.connect_over_cdp('http://127.0.0.1:9333').contexts[0]; c.set_default_timeout(0)
    g=c.new_page(); g.goto('https://example.com')
    g.add_script_tag(content="window.chrome=window.chrome||{};chrome.i18n={detectLanguage:async()=>({isReliable:false,languages:[]})};"+src[a:b]+";window.run=x=>{window.out=null;const t=performance.now();builtInProofread(x).then(r=>out={r,ms:Math.round(performance.now()-t)},e=>out={e:String(e),ms:Math.round(performance.now()-t)})}")
    res=[]
    for x in T:
        g.evaluate('x=>run(x)',x); t=time.time()
        while time.time()-t<240 and not g.evaluate('window.out'): time.sleep(.5)
        r=g.evaluate('window.out'); res.append(r); print(json.dumps([x,r],ensure_ascii=False),flush=True)
