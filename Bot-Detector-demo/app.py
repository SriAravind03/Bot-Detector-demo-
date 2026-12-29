"""Local form demonstration using a single honeypot signal."""
from flask import Flask, render_template, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.after_request
def private(response):
    response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/submit")
def submit():
    if any(value.strip() for value in request.form.getlist("middle_name")):
        return render_template("index.html", result="blocked"), 403
    names = request.form.getlist("username")
    if len(names) != 1 or not 1 <= len(names[0].strip()) <= 64:
        return render_template("index.html", result="invalid"), 400
    return render_template("index.html", result="accepted", name=names[0].strip())


@app.errorhandler(413)
def too_large(_error):
    return render_template("index.html", result="large"), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1")
