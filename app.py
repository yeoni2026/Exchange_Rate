from flask import Flask, render_template, request
from handle_api import get_exchange_rate

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        from_currency = request.form.get("from_currency")
        to_currency = request.form.get("to_currency")
        amount = request.form.get("amount")
        result = str(float(amount) * get_exchange_rate(from_currency, to_currency))
    
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)