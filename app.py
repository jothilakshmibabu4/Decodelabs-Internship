from flask import Flask, render_template
import json
import random

app = Flask(__name__)

@app.route("/")
def home():
    with open("quotes.json", "r", encoding="utf-8") as file:
        quotes = json.load(file)

    quote = random.choice(quotes)

    return render_template("index.html", quote=quote["quote"])

if __name__ == "__main__":
    app.run(debug=True)