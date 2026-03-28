import json
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def load_tasks():
    try:
        with open("tasks.json", mode="r") as file:
            data = json.load(file)
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_tasks(tasks):
    with open("tasks.json", mode="w") as f:
        json.dump(tasks, f)

@app.route("/", methods=["GET"])
def main():
    tasks = load_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    all_tasks = load_tasks()
    new_task = request.form.get('New_task')
    if new_task.strip() == "":
        return redirect(url_for("main"))

    new_unique_id = len(all_tasks) + 1
    new__added_task = {
        "id": new_unique_id,
        "task": new_task,
        "completed": False
    }
    all_tasks.append(new__added_task)
    save_tasks(all_tasks)
    return redirect(url_for("main"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    all_tasks = load_tasks()
    all_tasks = [task for task in all_tasks if task["id"] != task_id]
    save_tasks(all_tasks)
    return redirect(url_for("main"))

@app.route("/complete/<int:task_id>", methods=["POST"])
def mark_complete(task_id):
    all_tasks = load_tasks()
    for task in all_tasks:
        if task["id"] == task_id:
            task["completed"] = True
    save_tasks(all_tasks)
    return redirect(url_for("main"))
    

app.run(debug=True)