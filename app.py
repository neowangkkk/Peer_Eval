from flask import Flask, render_template, request, redirect, url_for, flash
import csv
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "peer-eval-secret-key"

CSV_FILE = "responses.csv"

CRITERIA = [
    "Attends group meetings regularly and arrives on time.",
    "Completes group assignments on time.",
    "Responds to group messages (e.g., on Teams, WhatsApp, email) in a timely and constructive manner.",
    "Proactively communicates their progress, questions, or difficulties to the group rather than staying silent.",
    "When this member encountered obstacles or could not fulfill a commitment, they informed the group early enough for the team to adjust.",
]

HEADERS = [
    "timestamp",
    "evaluator_name",
    "member1_name", "member2_name", "member3_name", "member4_name",
]
for i in range(1, 5):
    for j in range(1, 6):
        HEADERS.append(f"member{i}_q{j}")
    HEADERS.append(f"member{i}_total")
HEADERS += ["feedback_effectiveness", "feedback_behaviors"]


def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)


@app.route("/")
def index():
    return render_template("form.html", criteria=CRITERIA)


@app.route("/submit", methods=["POST"])
def submit():
    data = request.form
    evaluator = data.get("evaluator_name", "").strip()

    if not evaluator:
        flash("Please enter your name.")
        return redirect(url_for("index"))

    row = [datetime.now().strftime("%Y-%m-%d %H:%M:%S"), evaluator]

    for i in range(1, 5):
        member_name = data.get(f"member{i}_name", "").strip()
        row.append(member_name)

    for i in range(1, 5):
        total = 0
        for j in range(1, 6):
            score = data.get(f"member{i}_q{j}", "")
            score_int = int(score) if score else 0
            total += score_int
            row.append(score_int)
        row.append(total)

    row.append(data.get("feedback_effectiveness", "").strip())
    row.append(data.get("feedback_behaviors", "").strip())

    init_csv()
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(row)

    flash("Thank you! Your peer evaluation has been submitted successfully.")
    return redirect(url_for("index"))


@app.route("/results")
def results():
    init_csv()
    rows = []
    with open(CSV_FILE, "r") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append(r)
    return render_template("results.html", rows=rows, criteria=CRITERIA)


if __name__ == "__main__":
    init_csv()
    app.run(debug=True, port=5000)
