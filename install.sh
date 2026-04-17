#!/bin/bash

echo "Installing Screen Translator..."

sudo apt update
sudo apt install -y tesseract-ocr tesseract-ocr-eng tesseract-ocr-rus tesseract-ocr-nld xclip flameshot zenity python3-venv

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

echo "Done!"
