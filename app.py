from flask import Flask, jsonify
app = Flask(__name__)
@app.route("/")
def home():
    return jsonify({


        "message":"wELCOME TO DEVOPS CI CD PROJECT"
        "STUTES":"Application runninf sucessfully"

    })
@app.route("/health")