from flask import Flask, render_template, request

from emotion_engine import analyze_text


app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/analyze")
def analyze():
    text = request.form.get("text", "").strip()
    result = analyze_text(text)
    return render_template("index.html", text=text, result=result)


if __name__ == "__main__":
    app.run(debug=True)
