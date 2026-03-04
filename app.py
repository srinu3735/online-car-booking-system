from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)

BOOKING_FILE = "data/bookings.csv"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/book", methods=["POST"])
def book():
    name = request.form["name"]
    phone = request.form["phone"]
    car = request.form["car"]
    date = request.form["date"]

    new_entry = pd.DataFrame([[name, car, phone, date]],
                             columns=["name", "car", "phone", "date"])

    if os.path.exists(BOOKING_FILE):
        old = pd.read_csv(BOOKING_FILE)
        final = pd.concat([old, new_entry], ignore_index=True)
    else:
        final = new_entry

    final.to_csv(BOOKING_FILE, index=False)

    return render_template("confirm.html", name=name, car=car, date=date)

if __name__ == "__main__":
    app.run(debug=True)