"""Corrects the example texts for the store pictures with the extension's own Gemini instruction -> examples.json"""
import json, os, pathlib, urllib.request
HERE = pathlib.Path(__file__).resolve().parent
key = os.environ["GEMINI_API_KEY"]
src = (HERE.parent / "background.js").read_text(); i = src.index('"You are a meticulous'); instr = json.loads(src[i:src.index('";', i) + 1])
T = {
 "en": "Hi Tom, i has a question about the meeting tomorow. Can you send me the informations please?",
 "de": "Hallo Tom, der Chef hat gesagt das wir das Projekt bis freitag fertig machen muss.",
 "fr": "Bonjour Marie, je suis aller au marché hier et j'ai acheter des pomme pour toi.",
 "es": "Hola Ana, ayer yo fue al mercado y compre muchas manzana para ti.",
 "ja": "田中さん、明日の会議の時間を教えてくだい。資料はもう送りまた。",
 "ru": "Привет, Анна! Я вчера хадил в магазин и купил много яблак для тибя.",
 "tr": "Merhaba Ayşe, dün markete gitim ve senin için elma aldim. Yarın saat kaçta geliyorsn?",
 "id": "Halo Budi, kemarin saya pergi ke pasar dan mebeli banyak apel untk kamu.",
 "ar": "مرحبا سارة، ذهبت امس الى السوق واشتريت تفاح كثير.",
}
out = {}
for l, t in T.items():
    q = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-lite-latest:generateContent", json.dumps({"contents": [{"role": "user", "parts": [{"text": f"{instr} Now proofread the following text:{t}"}]}]}).encode(), {"Content-Type": "application/json", "x-goog-api-key": key})
    out[l] = [t, json.load(urllib.request.urlopen(q, timeout=30))["candidates"][0]["content"]["parts"][0]["text"].strip()]
    print(l, out[l][1])
json.dump(out, open(HERE / "examples.json", "w"), ensure_ascii=False, indent=1)
