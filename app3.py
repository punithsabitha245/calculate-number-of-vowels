from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    count = 0
    text = ""

    if request.method == "POST":
        text = request.form["text"]
        count = sum(1 for ch in text.lower() if ch in "aeiou")

    return render_template("index.html", count=count, text=text)

if __name__ == "__main__":
    app.run(debug=True, port=5000)