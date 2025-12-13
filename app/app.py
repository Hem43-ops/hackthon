from flask import Flask, render_template, request, redirect, jsonify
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
client = MongoClient(uri, server_api=ServerApi('1'))

# Ping server to confirm connection
try:
    client.admin.command('ping')
    print("Connected to MongoDB successfully!")
except Exception as e:
    print("Could not connect to MongoDB:", e)

# Choose database and collection
db = client["test_db"]
jobs_collection = db["jobs"]
user_db = client["citizen_db"]
citizens_collection = user_db["citizens"]


def fetch_jobs_as_text():
    jobs = jobs_collection.find()

    output_lines = []

    for job in jobs:
        title = job.get("title", "N/A")
        duration = job.get("duration", "N/A")

        line = f"job: {title}, duration: {duration};"
        output_lines.append(line)

    # Join all jobs into one text block
    return "\n".join(output_lines)


@app.route("/", methods=["POST", "GET"])
def home():
    return render_template("index.html")

@app.route("/api/generate", methods=["POST"])
def prompt():
    if request.method == "POST":
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        address = request.form.get('address')
        dob = request.form.get('dob')
        gender = request.form.get('gender')
        state = request.form.get('state')
        skill = request.form.get('skill')
        edu = request.form.get('edu')
        intrest = request.form.get('Interests')

        # Debug print
        print("Received Info:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")
        print(f"Address: {address}")
        print(f"DOB: {dob}")
        print(f"Gender: {gender}")
        print(f"State: {state}")
        print(f"DOB: {skill}")
        print(f"Gender: {edu}")
        print(f"State: {intrest}")

        user_data = {
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "dob": dob,
            "gender": gender,
            "state": state,
            "skill": skill,
            "edu": edu,
            "intrest": intrest
        }   

        citizens_collection.insert_one(user_data)


        client = genai.Client(api_key=key)
        text_output = fetch_jobs_as_text()
        response = client.models.generate_content(
            model="gemini-2.5-flash", contents=f"""You are a career guidance assistant working for a government employment portal.

            Your task is to help users identify suitable job types based on their background among the jobs given to you

            First, analyze the user's message.
            Then suggest max 5 suitable jobs from the job pool.
            For each job type, provide: 
            # Job title
            # duration
            # type of job remote or offline
            # salary
            # phone number, email

            seperate each line with "<br>"
            
            Sugest the jobs in descending order of relevance
            JOBS:
            {fetch_jobs_as_text()}

            USER DATA:
            gender: {gender}, dob: {dob}, Education level: {edu}, Skills: {skill}, Interests: {intrest}, area: {state} 
            """
        )
        print(response)
        return render_template("response.html", text=response.text)

@app.route("/admin", methods=["POST", "GET"])
def adminPage():

    if request.method == "GET":
        return render_template("admin.html")
    else:
        job_data = {
        "title": request.form.get("title"),
        "duration": request.form.get("duration"),
        "job_type": request.form.get("job_type"),  # remote / offline
        "qualification": request.form.get("qualification"),
        "skills": [skill.strip() for skill in request.form.get("skills", "").split(",")],
        "salary": request.form.get("salary"),
        "contact": {
            "phone": request.form.get("phone"),
            "email": request.form.get("email")
        },
        "special_criteria": request.form.get("criteria"),
        "status": "active",
        "area": request.form.get("email")
    }
        jobs_collection.insert_one(job_data)
        return redirect("/admin")  # or success page



        # Job title
        # duration
        # type remote or offline
        # qualification
        # skill
        # salary
        # phone number, email
        # special criteria

@app.route("/admin/login", methods=["POST"])
def admin_login():
    print("HERE")
    data = request.get_json()

    if not data:
        return jsonify({"success": False}), 400

    login_id = data.get("loginId")
    password = data.get("password")

    # Basic validation
    if not login_id or not password:
        return jsonify({"success": False}), 400

    # AUTH CHECK
    if login_id == "HEM" and password == "12345678":
        return jsonify({"success": True})

    return jsonify({"success": False})


@app.route("/admin/dashboard")
def admin_dashboard():
    return render_template("admin.html")


if __name__ == "__main__":
    app.run(debug=True)
