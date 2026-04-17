# ===== CONFIG =====

import os
os.environ["GTK_APPLICATION_ID"] = "screen-translator"
import subprocess
import sys
from pathlib import Path

import requests
from PIL import Image, ImageOps, ImageEnhance

# ===== CONFIG =====
TARGET_LANG = "ru"
OCR_LANGS = "eng"   # start with eng; add nld/rus only if needed
IMG_PATH = "/tmp/screen_translate_capture.png"
PROCESSED_IMG_PATH = "/tmp/screen_translate_processed.png"
MODEL = "gpt-5.4-mini"


def run_command(cmd, check=True):
    result = subprocess.run(cmd, capture_output=True, text=True)
    if check and result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"Command failed: {' '.join(cmd)}")
    return result


def show_error(message: str):
    subprocess.run(["zenity", "--error", "--width=700", "--text", message])


def show_info(message: str):
    with open("/tmp/translation.txt", "w", encoding="utf-8") as f:
        f.write(message)

    subprocess.run([
        "zenity",
        "--text-info",
	"--editable",
        "--width=900",
        "--height=700",
        "--title=Translation",
        "--filename=/tmp/translation.txt"
    ])




def copy_to_clipboard(text: str):
    subprocess.run(
        ["xclip", "-selection", "clipboard"],
        input=text,
        text=True,
        check=False,
    )


def capture_area(image_path: str):
    result = subprocess.run(["gnome-screenshot", "-a", "-f", image_path])
    if result.returncode != 0:
        raise RuntimeError("Screen capture was cancelled or failed.")


def preprocess_image(input_path: str, output_path: str):
    # Better OCR for light text on dark backgrounds
    img = Image.open(input_path).convert("L")
    img = ImageEnhance.Contrast(img).enhance(2.0)
    img = ImageOps.invert(img)
    img = img.point(lambda p: 255 if p > 140 else 0)
    img.save(output_path)


def extract_text(image_path: str, langs: str) -> str:
    result = run_command(
        ["tesseract", image_path, "stdout", "-l", langs, "--oem", "3", "--psm", "3"],
        check=False,
    )
    text = result.stdout.strip()
    if not text:
        raise RuntimeError("No text was detected in the selected area.")
    return text


def translate_text_ai(text: str, target_lang: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set.")

    response = requests.post(
        "https://api.openai.com/v1/responses",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": MODEL,
            "input": (
                f"Translate the following text into {target_lang}. "
                "Preserve line breaks and structure where possible. "
                "Return only the translation.\n\n"
                f"{text}"
            ),
        },
        timeout=60,
    )

    if response.status_code != 200:
        raise RuntimeError(f"OpenAI API error {response.status_code}: {response.text}")

    data = response.json()

    # Responses API commonly exposes output_text directly or via output/content
    if "output_text" in data and data["output_text"]:
        return data["output_text"].strip()

    try:
        return data["output"][0]["content"][0]["text"].strip()
    except Exception:
        raise RuntimeError(f"Unexpected OpenAI response format: {data}")


def main():
    try:
        Path(IMG_PATH).parent.mkdir(parents=True, exist_ok=True)

        capture_area(IMG_PATH)
        preprocess_image(IMG_PATH, PROCESSED_IMG_PATH)

        ocr_text = extract_text(PROCESSED_IMG_PATH, OCR_LANGS)
        translated = translate_text_ai(ocr_text, TARGET_LANG)

        copy_to_clipboard(translated)
        show_info(translated)

    except Exception as e:
        show_error(str(e))
        sys.exit(1)


if __name__ == "__main__":
    main() 
