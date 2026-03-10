from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

tasks = ["Finish CSC 330 midterm", "Deploy app to GCP VM"]

@app.route("/")
def home():
    now = datetime.now()
    current_date = now.strftime("%B %d, %Y")
    current_time = now.strftime("%I:%M %p")
    return render_template("index.html", tasks=tasks, current_date=current_date, current_time=current_time)

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")
    if task and task.strip():
        tasks.append(task.strip())
    return redirect(url_for("home"))

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8080)
