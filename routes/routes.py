from flask import render_template, jsonify
from app import app

clicks=0

@app.route("/")
def main():
    return render_template('main.html')

@app.route("/click_one", methods=["POST"])
def click_one():
    global clicks
    clicks+=1
    return jsonify({"clicks": clicks})

@app.route("/click_five", methods=["POST"])
def click_five():
    global clicks
    clicks += 5
    return jsonify({"clicks": clicks})

@app.route("/minus_three", methods = ["POST"])
def minus_three():
    global clicks
    clicks-=3
    return jsonify({"clicks": clicks})

@app.route("/reset", methods=["POST"])
def reset():
    global clicks
    clicks = 0
    return jsonify({"clicks": clicks})
