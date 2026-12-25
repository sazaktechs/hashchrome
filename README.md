<p align="center">
  <img src="icon128.png">
</p>

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Chrome Web Store](https://img.shields.io/chrome-web-store/v/nkmhiiaddgijccgppefkaedjddnhnomd.svg)](https://chrome.google.com/webstore/detail/nkmhiiaddgijccgppefkaedjddnhnomd)
# HashChrome

## Description

HashChrome is a Chrome extension that helps users proofread their messages: free with the AI model built into Chrome, or with their own OpenAI or Gemini API key.

### Key Features
- Without a key: Chrome's built-in AI. It runs on the user's computer and HashChrome does not send the text anywhere. English, German, Spanish, French and Japanese; Chrome 138 or newer on a desktop computer that Chrome finds strong enough.
- Or with a key: users enter their OpenAI or Gemini API key in the extension’s popup and save it.
- Press `Ctrl+Shift+K` (Windows/Linux) or `Cmd+Shift+K` (Mac) to proofread.
- Alternatively, right-click and select "Proofread."
- If no text is selected, the entire message is corrected; otherwise, only the selected portion. Ctrl+Z takes it back.
- With a key, the text goes directly to OpenAI or Google.
- Users can verify if their API key is valid and remove it when needed.

<p align="center">
  <img src="images/slack_before.jpg" width="300">
  <img src="images/slack_after.jpg" width="300">
</p>

## Installation Guide

### Install from Chrome Web Store
[HashChrome on Chrome Web Store](https://chromewebstore.google.com/detail/hashchrome/nkmhiiaddgijccgppefkaedjddnhnomd)

### Manual Installation
1. Clone this repository:
   ```sh
   git clone https://github.com/sazaktechs/hashchrome.git
   ```
2. Open Chrome and navigate to `chrome://extensions/`.
3. Enable **Developer mode** (toggle in the top-right corner).
4. Click **Load unpacked** and select the cloned `hashchrome` directory.
5. The extension is now installed and ready to use.

## Usage Instructions
1. Click on the HashChrome extension icon.
2. Choose the free AI (Chrome downloads its model once) or save your OpenAI or Gemini API key.
3. Proofread messages:
   - Press `Ctrl+Shift+K` (Windows/Linux) or `Cmd+Shift+K` (Mac).
   - Or right-click a message and select **Proofread**.
4. Manage your API key:
   - Check if the key is valid.
   - Remove the key if needed.

## Development & Contribution Guide

### Setting Up the Project
1. Clone the repository:
   ```sh
   git clone https://github.com/sazaktechs/hashchrome.git
   ```
2. Load the extension as an unpacked extension in Chrome (see manual installation steps above).
3. Start contributing!

### Test
`python test/extension.py` loads the extension into Chromium (needs playwright). Chrome's AI model is a stand-in there.

### Release
- `python pack.py hashchrome.zip` packs the zip for the store.
- `store/` has everything of the store listing: `texts.py` (descriptions in 9 languages), `pictures.py` (makes `store/pictures/`), `examples.py` (the corrections in the pictures are real answers) and `first-use.mp4`, a video of the first use.
- `store/privacy_form.py` has the answers for the privacy page and the note for the reviewer.
- `test/real-ai/` runs the corrections with Chrome's real AI.

### Contribution Guidelines
- Fork the repository.
- Create a feature branch: `git checkout -b feature-name`.
- Commit your changes: `git commit -m "Add feature-name"`.
- Push to your fork and create a pull request.
- Follow coding standards and document your changes.

## License
This project is licensed under the [MIT License](LICENSE).
