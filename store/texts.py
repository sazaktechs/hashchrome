"""Store texts and picture captions of HashChrome 2.6 in all languages of the listing.
c = captions: (1 headline, before, after) (2 headline, points) (3 headline, line)"""
FREE = {"en", "de", "fr", "es", "ja"}  # languages that Chrome's own AI can correct
D = {
"en": """HashChrome helps you fix spelling, grammar and punctuation in text boxes on most websites.

Write your text, then press Ctrl+Shift+K (Mac: Cmd+Shift+K), or right-click and choose "Proofread with HashChrome". Ctrl+Z brings the old text back.

FREE, WITHOUT AN ACCOUNT
Uses the AI built into Chrome. It runs on your computer and HashChrome does not send your text anywhere. Chrome downloads the AI once (about 3 GB; 22 GB of free space needed). For English, German, Spanish, French and Japanese.

WITH YOUR OWN OPENAI OR GEMINI API KEY
For other languages, or for computers that cannot run Chrome's AI. Your text then goes directly to OpenAI or Google, and they may charge you.

Needs Chrome 138 or newer on a computer. Does not work on phones. HashChrome does not read password fields. AI can make mistakes, so read the result before you send it.""",
"de": """HashChrome hilft dir, Rechtschreibung, Grammatik und Zeichensetzung in Textfeldern auf den meisten Websites zu verbessern.

Schreib deinen Text und drück Strg+Umschalt+K (Mac: Cmd+Umschalt+K), oder klick mit der rechten Maustaste und wähle „Proofread with HashChrome“. Mit Strg+Z kommt der alte Text zurück.

KOSTENLOS, OHNE KONTO
Nutzt die KI, die in Chrome steckt. Sie läuft auf deinem Computer, und HashChrome schickt deinen Text nirgendwohin. Chrome lädt die KI einmal herunter (etwa 3 GB; 22 GB freier Speicher nötig). Für Deutsch, Englisch, Spanisch, Französisch und Japanisch.

MIT EIGENEM API-SCHLÜSSEL VON OPENAI ODER GEMINI
Für andere Sprachen oder für Computer, auf denen Chromes KI nicht läuft. Dein Text geht dann direkt an OpenAI oder Google, und dort können Kosten entstehen.

Braucht Chrome 138 oder neuer auf einem Computer. Funktioniert nicht auf Handys. Die Bedienung ist auf Englisch. HashChrome liest keine Passwortfelder. KI kann Fehler machen, lies das Ergebnis also, bevor du es abschickst.""",
"fr": """HashChrome vous aide à corriger l'orthographe, la grammaire et la ponctuation dans les champs de texte de la plupart des sites web.

Écrivez votre texte, puis appuyez sur Ctrl+Maj+K (Mac : Cmd+Maj+K), ou faites un clic droit et choisissez « Proofread with HashChrome ». Ctrl+Z rétablit l'ancien texte.

GRATUIT, SANS COMPTE
Utilise l'IA intégrée à Chrome. Elle fonctionne sur votre ordinateur et HashChrome n'envoie votre texte nulle part. Chrome télécharge l'IA une seule fois (environ 3 Go ; 22 Go d'espace libre nécessaires). Pour le français, l'anglais, l'allemand, l'espagnol et le japonais.

AVEC VOTRE PROPRE CLÉ API OPENAI OU GEMINI
Pour les autres langues, ou pour les ordinateurs qui ne peuvent pas utiliser l'IA de Chrome. Votre texte est alors envoyé directement à OpenAI ou à Google, qui peuvent vous facturer.

Nécessite Chrome 138 ou plus récent sur un ordinateur. Ne fonctionne pas sur téléphone. L'interface est en anglais. HashChrome ne lit pas les champs de mot de passe. L'IA peut se tromper : relisez le résultat avant de l'envoyer.""",
"es": """HashChrome te ayuda a corregir la ortografía, la gramática y la puntuación en los campos de texto de la mayoría de los sitios web.

Escribe tu texto y pulsa Ctrl+Mayús+K (Mac: Cmd+Mayús+K), o haz clic derecho y elige «Proofread with HashChrome». Con Ctrl+Z vuelve el texto anterior.

GRATIS, SIN CUENTA
Usa la IA integrada en Chrome. Funciona en tu ordenador y HashChrome no envía tu texto a ningún sitio. Chrome descarga la IA una sola vez (unos 3 GB; hacen falta 22 GB libres). Para español, inglés, alemán, francés y japonés.

CON TU PROPIA CLAVE API DE OPENAI O GEMINI
Para otros idiomas, o para ordenadores que no pueden usar la IA de Chrome. En ese caso tu texto va directamente a OpenAI o Google, que pueden cobrarte.

Necesita Chrome 138 o posterior en un ordenador. No funciona en móviles. La interfaz está en inglés. HashChrome no lee campos de contraseña. La IA puede equivocarse: lee el resultado antes de enviarlo.""",
"ja": """HashChromeは、ほとんどのウェブサイトの入力欄で、スペル、文法、句読点の間違いを直すお手伝いをします。

文章を書いて Ctrl+Shift+K（Mac：Cmd+Shift+K）を押すか、右クリックして「Proofread with HashChrome」を選んでください。Ctrl+Z で元の文章に戻せます。

無料、アカウント不要
Chromeに内蔵されたAIを使います。AIはお使いのパソコン上で動き、HashChromeが文章をどこかに送ることはありません。ChromeがAIを一度だけダウンロードします（約3 GB、22 GBの空き容量が必要）。対応言語は日本語、英語、ドイツ語、スペイン語、フランス語です。

自分のOpenAIまたはGeminiのAPIキーを使う場合
その他の言語や、ChromeのAIが動かないパソコン向けです。文章はOpenAIまたはGoogleに直接送られ、料金がかかることがあります。

パソコン版のChrome 138以降が必要です。スマートフォンでは使えません。画面の表示は英語です。HashChromeはパスワード欄を読み取りません。AIは間違えることがあるので、送信する前に結果を確認してください。""",
"ru": """HashChrome помогает исправлять орфографию, грамматику и пунктуацию в текстовых полях на большинстве сайтов.

Напишите текст и нажмите Ctrl+Shift+K (Mac: Cmd+Shift+K) или щёлкните правой кнопкой мыши и выберите «Proofread with HashChrome». Ctrl+Z возвращает прежний текст.

ДЛЯ РУССКОГО ЯЗЫКА НУЖЕН СВОЙ API-КЛЮЧ OPENAI ИЛИ GEMINI
Ваш текст отправляется напрямую в OpenAI или Google, и они могут взимать плату. Ключ хранится в вашем браузере.

БЕСПЛАТНО, БЕЗ АККАУНТА И КЛЮЧА
Для английского, немецкого, испанского, французского и японского HashChrome использует ИИ, встроенный в Chrome. Он работает на вашем компьютере, и HashChrome никуда не отправляет ваш текст. Chrome загружает ИИ один раз (около 3 ГБ; нужно 22 ГБ свободного места).

Бесплатному режиму нужен Chrome 138 или новее на достаточно мощном компьютере. На телефонах не работает. Интерфейс на английском языке. HashChrome не читает поля паролей. ИИ может ошибаться, поэтому прочитайте результат перед отправкой.""",
"tr": """HashChrome, çoğu web sitesindeki metin kutularında yazım, dil bilgisi ve noktalama hatalarını düzeltmene yardım eder.

Metnini yaz, sonra Ctrl+Shift+K'ye bas (Mac: Cmd+Shift+K) ya da sağ tıklayıp "Proofread with HashChrome"u seç. Ctrl+Z eski metni geri getirir.

TÜRKÇE İÇİN KENDİ OPENAI VEYA GEMINI API ANAHTARIN GEREKİR
Metnin doğrudan OpenAI'a veya Google'a gider, onlar ücret alabilir. Anahtar kendi tarayıcında saklanır.

ÜCRETSİZ, HESAPSIZ VE ANAHTARSIZ
İngilizce, Almanca, İspanyolca, Fransızca ve Japonca için Chrome'un içindeki yapay zekayı kullanır. Bilgisayarında çalışır, HashChrome metnini hiçbir yere göndermez. Chrome yapay zekayı bir kez indirir (yaklaşık 3 GB; 22 GB boş alan gerekir).

Ücretsiz kullanım için yeterince güçlü bir bilgisayarda Chrome 138 veya daha yenisi gerekir. Telefonda çalışmaz. Menüler İngilizcedir. HashChrome şifre alanlarını okumaz. Yapay zeka hata yapabilir, göndermeden önce sonucu oku.""",
"id": """HashChrome membantu Anda memperbaiki ejaan, tata bahasa, dan tanda baca di kotak teks pada sebagian besar situs web.

Tulis teks Anda, lalu tekan Ctrl+Shift+K (Mac: Cmd+Shift+K), atau klik kanan dan pilih "Proofread with HashChrome". Ctrl+Z mengembalikan teks lama.

UNTUK BAHASA INDONESIA, ANDA PERLU KUNCI API OPENAI ATAU GEMINI SENDIRI
Teks Anda dikirim langsung ke OpenAI atau Google, dan mereka mungkin mengenakan biaya. Kunci disimpan di browser Anda.

GRATIS, TANPA AKUN DAN TANPA KUNCI
Untuk bahasa Inggris, Jerman, Spanyol, Prancis, dan Jepang, HashChrome memakai AI bawaan Chrome. AI ini berjalan di komputer Anda dan HashChrome tidak mengirim teks Anda ke mana pun. Chrome mengunduh AI ini satu kali (sekitar 3 GB; perlu 22 GB ruang kosong).

Mode gratis memerlukan Chrome 138 atau yang lebih baru di komputer yang cukup kuat. Tidak berfungsi di ponsel. Tampilannya berbahasa Inggris. HashChrome tidak membaca kolom kata sandi. AI bisa salah, jadi baca hasilnya sebelum mengirim.""",
"ar": """يساعدك HashChrome على تصحيح الإملاء والقواعد وعلامات الترقيم في مربعات النص على معظم المواقع.

اكتب نصك ثم اضغط Ctrl+Shift+K (على Mac: ‏Cmd+Shift+K)، أو انقر بزر الفأرة الأيمن واختر "Proofread with HashChrome". يعيد Ctrl+Z النص القديم.

للغة العربية تحتاج إلى مفتاح API خاص بك من OpenAI أو Gemini
يُرسل نصك مباشرة إلى OpenAI أو Google، وقد تُفرض عليك رسوم. يُحفظ المفتاح في متصفحك.

مجانًا، بلا حساب وبلا مفتاح
للإنجليزية والألمانية والإسبانية والفرنسية واليابانية يستخدم HashChrome الذكاء الاصطناعي المدمج في Chrome. يعمل على حاسوبك، ولا يرسل HashChrome نصك إلى أي مكان. ينزّله Chrome مرة واحدة (حوالي 3 غيغابايت، ويلزم 22 غيغابايت من المساحة الفارغة).

يحتاج الوضع المجاني إلى Chrome 138 أو أحدث على حاسوب قوي بما يكفي. لا يعمل على الهواتف. الواجهة باللغة الإنجليزية. لا يقرأ HashChrome حقول كلمات المرور. قد يخطئ الذكاء الاصطناعي، لذا اقرأ النتيجة قبل إرسالها.""",
}
C = {
"en": (("Fix your writing with one shortcut", "Before", "After"), ("Free, without an account", ["Uses the AI built into Chrome", "HashChrome does not send your text anywhere", "English, German, Spanish, French, Japanese"], "Other languages: with your own OpenAI or Gemini key"), ("Or just right-click", "Works in text boxes on most websites. Ctrl+Z brings the old text back.")),
"de": (("Texte verbessern mit einer Tastenkombination", "Vorher", "Nachher"), ("Kostenlos, ohne Konto", ["Nutzt die KI, die in Chrome steckt", "HashChrome schickt deinen Text nirgendwohin", "Deutsch, Englisch, Spanisch, Französisch, Japanisch"], "Andere Sprachen: mit eigenem Schlüssel von OpenAI oder Gemini"), ("Oder einfach mit Rechtsklick", "In Textfeldern auf den meisten Websites. Strg+Z holt den alten Text zurück.")),
"fr": (("Corrigez vos textes avec un raccourci", "Avant", "Après"), ("Gratuit, sans compte", ["Utilise l'IA intégrée à Chrome", "HashChrome n'envoie votre texte nulle part", "Français, anglais, allemand, espagnol, japonais"], "Autres langues : avec votre propre clé OpenAI ou Gemini"), ("Ou un simple clic droit", "Dans les champs de texte de la plupart des sites. Ctrl+Z rétablit l'ancien texte.")),
"es": (("Corrige tus textos con un atajo", "Antes", "Después"), ("Gratis, sin cuenta", ["Usa la IA integrada en Chrome", "HashChrome no envía tu texto a ningún sitio", "Español, inglés, alemán, francés, japonés"], "Otros idiomas: con tu propia clave de OpenAI o Gemini"), ("O simplemente clic derecho", "En los campos de texto de la mayoría de los sitios. Ctrl+Z recupera el texto anterior.")),
"ja": (("ショートカットひとつで文章を修正", "修正前", "修正後"), ("無料、アカウント不要", ["Chromeに内蔵されたAIを使用", "HashChromeは文章をどこにも送りません", "日本語、英語、ドイツ語、スペイン語、フランス語"], "その他の言語：自分のOpenAIまたはGeminiのキーで"), ("右クリックでもOK", "ほとんどのサイトの入力欄で使えます。Ctrl+Zで元の文章に戻せます。")),
"ru": (("Исправляйте тексты одним сочетанием клавиш", "До", "После"), ("Для русского: свой API-ключ", ["Ключ OpenAI или Gemini", "Ключ хранится в вашем браузере", "Текст идёт напрямую в OpenAI или Google"], "Английский, немецкий, испанский, французский, японский: бесплатно, без ключа"), ("Или просто правой кнопкой мыши", "В текстовых полях на большинстве сайтов. Ctrl+Z возвращает прежний текст.")),
"tr": (("Yazını tek kısayolla düzelt", "Önce", "Sonra"), ("Türkçe için kendi API anahtarın", ["OpenAI veya Gemini anahtarı", "Anahtar kendi tarayıcında saklanır", "Metnin doğrudan OpenAI'a veya Google'a gider"], "İngilizce, Almanca, İspanyolca, Fransızca, Japonca: ücretsiz, anahtarsız"), ("Ya da sadece sağ tıkla", "Çoğu sitedeki metin kutularında çalışır. Ctrl+Z eski metni geri getirir.")),
"id": (("Perbaiki tulisan dengan satu pintasan", "Sebelum", "Sesudah"), ("Bahasa Indonesia: kunci API sendiri", ["Kunci OpenAI atau Gemini", "Kunci disimpan di browser Anda", "Teks dikirim langsung ke OpenAI atau Google"], "Inggris, Jerman, Spanyol, Prancis, Jepang: gratis, tanpa kunci"), ("Atau cukup klik kanan", "Di kotak teks pada sebagian besar situs. Ctrl+Z mengembalikan teks lama.")),
"ar": (("صحّح كتابتك باختصار واحد", "قبل", "بعد"), ("للعربية: مفتاح API خاص بك", ["مفتاح من OpenAI أو Gemini", "يُحفظ المفتاح في متصفحك", "يذهب نصك مباشرة إلى OpenAI أو Google"], "الإنجليزية والألمانية والإسبانية والفرنسية واليابانية: مجانًا وبلا مفتاح"), ("أو انقر بزر الفأرة الأيمن", "في مربعات النص على معظم المواقع. يعيد Ctrl+Z النص القديم.")),
}
