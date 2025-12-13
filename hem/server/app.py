from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
from google import genai
import requests

load_dotenv()
API_KEY=os.getenv("AIzaSyCHrrDPHM506fQLDV_kyuS8oDSKmVI6Pps")

app=Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    return render_template('index.html')

@app.route("/add", methods=["POST"])
def add():
    data = request.get_json()  # parse JSON from request body
    name = data.get("name")

    return jsonify({"message is": f"Hello, {name}!"})





if __name__=="__main__":
    app.run(port=5000, debug=True)

