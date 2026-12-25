"""Answers of the privacy page in the Chrome Web Store dashboard."""
FORM = {
    "purpose": "HashChrome corrects spelling, grammar and punctuation of the text that the user writes in a text box on a website. The user starts each correction with Ctrl+Shift+K or the right-click menu.",
    "contextMenus": "Adds one entry, \"Proofread with HashChrome\", to the right-click menu, so that the user can start a correction without the keyboard shortcut.",
    "activeTab": "Gives access to the current tab only after the user presses the shortcut or chooses the menu entry. The extension then reads the text box the user is in and puts the corrected text back. It has no access to other tabs or at other times.",
    "scripting": "Runs a function of the extension's own package in the current tab, after the user has started a correction: it reads the selected text or the text of the focused text box, shows a small \"Checking your text\" note and inserts the corrected text. Password fields are not read. No remote code is loaded.",
    "storage": "Saves the user's own OpenAI or Gemini API key, if the user adds one, and short status messages for the popup, in the browser's local storage. The key is only sent to OpenAI or Google, to check it and to make the corrections the user asks for. Without a key, Chrome's built-in AI is used and the extension does not send the text anywhere.",
}
# Data use: authentication information (the API key), personal communications and website content (the text to correct)
TEST_NOTE = '''No account needed. 1. Use desktop Chrome 138+ on a computer that supports Chrome's built-in AI (22 GB free disk space). 2. Click the HashChrome icon, then "Set it up for free" and wait for the download. 3. On any page, type "i has a question about the meeting tomorow" in a text box and press Ctrl+Shift+K, or right-click > "Proofread with HashChrome". Without the built-in AI: open "Advanced: use my own API key" and save an OpenAI or Gemini key.'''
