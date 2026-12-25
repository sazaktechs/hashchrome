// The popup's part for Chrome's built-in AI: is it there, and the one-time download (needs a click of the user)
(() => {
  const button = document.getElementById("useFree"),
    progress = document.getElementById("freeProgress"),
    text = document.getElementById("freeText"),
    setting = document.getElementById("freeSetting");
  // The same options as in background.js
  const languages = ["en", "de", "es", "fr", "ja"];
  const options = {
    expectedInputs: [{ type: "text", languages }],
    expectedOutputs: [{ type: "text", languages }],
  };
  const KNOWS = "English, German, Spanish, French and Japanese.";

  async function show() {
    const { apiKey } = await chrome.storage.local.get("apiKey");
    const status = "LanguageModel" in self ? await LanguageModel.availability(options) : "unavailable";
    button.hidden = progress.hidden = true;
    setting.hidden = status !== "unavailable" || !!apiKey || !("LanguageModel" in self);
    if (status === "unavailable")
      text.textContent = apiKey ? "" : "The free AI of Chrome is turned off or cannot run on this computer. Turn on \"Use on-device AI\" in Chrome's settings, or use your own API key.";
    else if (status === "available")
      text.textContent = apiKey
        ? "HashChrome uses your API key. Remove it to use the free AI of Chrome."
        : `\u2705 Ready, no key needed. Your text stays on this computer. Knows ${KNOWS}`;
    else {
      button.hidden = false;
      text.textContent = `Chrome downloads its own AI model once (a few GB). Your text stays on this computer. Knows ${KNOWS}`;
    }
    document.getElementById("free").hidden = !text.textContent;
  }

  button.addEventListener("click", async () => {
    button.hidden = true;
    progress.hidden = false;
    text.textContent = "Downloading… This can take a while.";
    try {
      const session = await LanguageModel.create({
        ...options,
        monitor: (m) => m.addEventListener("downloadprogress", (e) => (progress.value = e.loaded)),
      });
      session.destroy();
      await show();
    } catch (error) {
      await show();
      text.textContent = "The download did not work. Please try again. It needs 22 GB of free disk space.";
    }
  });
  // Chrome reports "unavailable" for a weak computer and for the setting that is off, and the setting can be off from the start
  setting.addEventListener("click", () => chrome.tabs.create({ url: "chrome://settings/ai/onDeviceAi" }));
  chrome.storage.onChanged.addListener((changes) => changes.apiKey && show()); // a key was saved or removed
  show();
})();
