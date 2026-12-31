from flask import Blueprint, render_template

from app.models.task import Task

tasks_bp = Blueprint(
    "tasks",
    __name__,
    url_prefix="/tasks"
)


@tasks_bp.route("/")
def index():
    tareas =  Task.query.all()

    return render_template("tasks.html", tareas=tareas)
