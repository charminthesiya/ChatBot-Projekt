import os
from flask import Flask, render_template

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TXT_PATH = os.path.join(BASE_DIR, "number_of_question.txt")

def load_txt_intents(file_path):
    data = []

    if not os.path.exists(file_path):
        print("TXT FILE NOT FOUND:", file_path)
        return data

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or ":" not in line:
                continue

            q_part, a_part = line.split(":", 1)

            questions = [q.strip() for q in q_part.split("|")]
            answers = [a.strip() for a in a_part.split("|")]

            data.append({
                "intent": "TXT",
                "questions": questions,
                "answers": answers
            })

    return data

@app.route("/")
def home():
    return render_template("dashboard.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/questions")
def questions():
    txt_data = load_txt_intents(TXT_PATH)
    print("LOADED TXT:", txt_data)  # debug
    return render_template("questions.html", txt_data=txt_data)

@app.route("/users")
def users():
    return render_template("users.html")

@app.route("/logs")
def logs():
    return render_template("logs.html")

@app.route("/activity")
def activity():
    return render_template("activity.html")

if __name__ == "__main__":
    app.run(debug=True)
