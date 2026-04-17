# 🧠 Screen Translator (Linux)

Lightweight desktop tool that lets you translate text directly from your screen.

Select any area → OCR → AI translation → result instantly.

---
![Demo](assets/screenshot.png)



## 🚀 Features

- 📸 Select any screen area
- 🔎 OCR using Tesseract
- 🌐 AI translation via OpenAI API
- 📋 Auto-copy result to clipboard
- 🪟 Scrollable popup window (Zenity)
- ⚡ Fast and minimal workflow

---

## 🛠 Tech Stack

- Python
- Tesseract OCR
- OpenAI API
- Zenity (UI)
- Flameshot / Screenshot tools
- xclip (clipboard)

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/screen-translator.git
cd screen-translator

Run install script:

./install.sh
▶️ Usage

Run the app:

python3 src/translate.py

Workflow:

Select screen area
OCR extracts text
AI translates it
Result appears in popup
Text is copied to clipboard
🔐 API Key Setup

Create a file:

mkdir -p ~/.config/screen-translator
nano ~/.config/screen-translator/openai_key

Paste your OpenAI API key inside (single line).

Protect it:

chmod 600 ~/.config/screen-translator/openai_key
🖥 Desktop Integration (Optional)

Create launcher:

nano ~/.local/share/applications/screen-translator.desktop

Paste:

[Desktop Entry]
Version=1.0
Name=Screen Translator
Exec=sh -c 'OPENAI_API_KEY="$(cat /home/YOUR_USERNAME/.config/screen-translator/openai_key)" /home/YOUR_USERNAME/screen-translator/venv/bin/python3 /home/YOUR_USERNAME/screen-translator/src/translate.py'
Icon=accessories-dictionary
Terminal=false
Type=Application
Categories=Utility;

Make executable:

chmod +x ~/.local/share/applications/screen-translator.desktop
💡 Example
Launch the app
Select part of screen (book, website, etc.)
Get instant translation
📊 Cost
~$0.0005 per translation (OpenAI API)
~100 translations/day ≈ $1–2/month
📌 Future Improvements
Hotkeys (global shortcut)
Overlay translation (like Google Lens)
Auto language detection
GUI settings panel
Translation history
Offline mode (LibreTranslate fallback)
