// The popup's main part: Chrome's own AI, free and without a key. The own API key is hidden behind a line below it.
(() => {
  const byId = (id) => document.getElementById(id);
  const button = byId("useFree"), progress = byId("freeProgress"), text = byId("freeText"), setting = byId("freeSetting"), key = byId("key");
  // The same options as in background.js
  const languages = ["en", "de", "es", "fr", "ja"];
  const options = {
    expectedInputs: [{ type: "text", languages }],
    expectedOutputs: [{ type: "text", languages }],
  };
  const keys = /mac/i.test(navigator.platform) ? "Cmd + Shift + K" : "Ctrl + Shift + K";
  const HOW = `Click into the text you wrote, for example an e-mail. Then press\n${keys}\nor right-click there and choose "Proofread with HashChrome".\n\nTo correct only a part, mark it first. Read the result before you send it: AI can make mistakes.`;
  const KNOWS = "For English, German, Spanish, French and Japanese.";
  const DOWNLOADING = "Downloading… This takes some minutes. Keep Chrome open. You can close this page and come back with a click on the HashChrome icon.";
  let busy = false; // this popup started the download and shows how far it is
  let shown; // what is shown now

  async function show() {
    const { apiKey } = await chrome.storage.local.get("apiKey");
    const supported = "LanguageModel" in self;
    const status = supported ? await LanguageModel.availability(options) : "unavailable";
    if (busy || shown === status + !!apiKey) return;
    shown = status + !!apiKey;
    button.hidden = progress.hidden = setting.hidden = true;
    if (apiKey) {
      text.textContent = `\u2705 Ready, with your API key.\n\n${HOW}`;
      key.open = true;
    } else if (status === "available") text.textContent = `\u2705 Ready!\n\n${HOW}\n\n${KNOWS}`;
    else if (status === "downloading") {
      // started before this popup was opened: Chrome goes on without it, but does not say how far it is
      progress.hidden = false;
      progress.removeAttribute("value");
      text.textContent = DOWNLOADING;
    } else if (status === "downloadable") {
      button.hidden = false;
      text.textContent = `Free, no account. Chrome downloads what it needs once (large, about 3 GB, best on Wi-Fi).\n\nHashChrome does not send your text anywhere.\n\n${KNOWS}`;
    } else if (supported) {
      // Chrome says the same for a weak computer and for the switch that is off, and the switch can be off from the start
      setting.hidden = false;
      text.textContent = 'One setting in Chrome must be on. Press the blue button, turn on "Use on-device AI" and come back here.\n\nIs it on already? Then update Chrome. If that does not help, this computer is too weak or too full for the free version (it needs 22 GB of free space).';
    } else {
      key.open = true;
      text.textContent = "This Chrome has no AI of its own. Update Chrome, or use an API key.";
    }
  }

  button.addEventListener("click", async () => {
    busy = button.hidden = true;
    progress.hidden = false;
    progress.value = 0;
    text.textContent = DOWNLOADING;
    let failed = false;
    try {
      const session = await LanguageModel.create({
        ...options,
        monitor: (m) => m.addEventListener("downloadprogress", (e) => (progress.value = e.loaded)),
      });
      session.destroy();
    } catch (error) {
      failed = true;
    }
    busy = false;
    shown = null;
    await show();
    if (failed) text.textContent = "The download did not work. Please try again. If it fails again, the computer may be too full: Chrome wants 22 GB of free space.";
  });
  setting.addEventListener("click", () => chrome.tabs.create({ url: "chrome://settings/ai/onDeviceAi" }));
  chrome.storage.onChanged.addListener((changes) => changes.apiKey && show()); // a key was saved or removed
  show();
  setInterval(show, 2000); // the download ends or the switch changes while the popup is open
})();
