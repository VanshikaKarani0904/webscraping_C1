from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    df = pd.read_csv("products.csv")
    search = request.form.get("search", "")
    if search:
        df = df[df["Title"].str.contains(search, case=False)]
    products = df.to_dict(orient="records")
    return render_template("index.html", products=products, search=search)

if __name__ == "__main__":
    app.run(debug=True)
