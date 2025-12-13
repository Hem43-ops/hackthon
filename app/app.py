from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from google import genai
import os
from dotenv import load_dotenv

app = Flask(__name__)
load_dotenv()

key = os.environ['GEMINI_API_KEY']

client = MongoClient("mongodb://localhost:27017/")
db = client["test_db"]
collection = db["users"]

collection.insert_one({"name": "Harry"})
users = collection.find()
usr = users.name

@app.route("/")
def home():
    client = genai.Client(api_key=key)

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents="Explain how AI works in a few words"
    )

    return render_template("index.html", text=response.text, user=usr)

if __name__ == "__main__":
    app.run(debug=True)
