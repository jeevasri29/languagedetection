from flask import Flask, render_template, request
from langdetect import detect

app = Flask(__name__)

language_map = {
    "en": "English",
    "ta": "Tamil",
    "hi": "Hindi",
    "fr": "French",
    "es": "Spanish",
    "de": "German",
    "it": "Italian",
    "pt": "Portuguese",
    "ru": "Russian",
    "ja": "Japanese",
    "ko": "Korean",
    "ar": "Arabic",
    "zh-cn": "Chinese"
}

@app.route("/", methods=["GET", "POST"])
def home():
    language = ""

    if request.method == "POST":
        text = request.form["text"]

        if text.strip():
            try:
                code = detect(text)
                language = language_map.get(code, code)
            except:
                language = "Unable to detect language"

    return render_template("index.html", language=language)

if __name__ == "__main__":
    app.run(debug=True)