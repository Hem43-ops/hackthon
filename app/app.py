from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from google import genai
import os
from dotenv import load_dotenv
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

app = Flask(__name__)
load_dotenv()

key = os.environ['GEMINI_API_KEY']

uri = "mongodb+srv://bhattaraid514_db_user:tAbzXsJCz0er8r6P@cluster0.tgg9lro.mongodb.net/?appName=Cluster0"
# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))
# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")

    db = client["test_db"]
    collection = db["users"]


except Exception as e:
    print(e)

    
usr = None

@app.route("/", methods=["POST", "GET"])
def home():
    if request.method == "POST":
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        address = request.form.get('address')
        dob = request.form.get('dob')
        gender = request.form.get('gender')
        state = request.form.get('state')

        # Debug print
        print("Received Info:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")
        print(f"Address: {address}")
        print(f"DOB: {dob}")
        print(f"Gender: {gender}")
        print(f"State: {state}")

        # Return JSON response (optional)
        return jsonify({
            "message": "Information received successfully",
            "data": {
                "name": name,
                "email": email,
                "phone": phone,
                "address": address,
                "dob": dob,
                "gender": gender,
                "state": state
            }
        })
    # client = genai.Client(api_key=key)
    # response = client.models.generate_content(
    #     model="gemini-2.5-flash", contents="Explain how AI works in a few words"
    # )
    return render_template("index.html")

@app.route("/api/generate", methods=["POST"])
def prompt():
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    address = request.form.get('address')
    dob = request.form.get('dob')
    gender = request.form.get('gender')
    state = request.form.get('state')

    # Debug print
    print("Received Info:")
    print(f"Name: {name}")
    print(f"Email: {email}")
    print(f"Phone: {phone}")
    print(f"Address: {address}")
    print(f"DOB: {dob}")
    print(f"Gender: {gender}")
    print(f"State: {state}")

    # Return JSON response (optional)
    return jsonify({
        "message": "Information received successfully",
        "data": {
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "dob": dob,
            "gender": gender,
            "state": state
        }
    })



if __name__ == "__main__":
    app.run(debug=True)
