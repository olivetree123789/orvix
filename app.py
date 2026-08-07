from flask import Flask, render_template, request
from brain import answer

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    response = ""

    if request.method == "POST":
        message = request.form["message"]
        response = answer(message)

    return render_template(
        "index.html",
        response=response
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)