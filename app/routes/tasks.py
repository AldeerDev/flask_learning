from flask import (
    Blueprint, 
    render_template,
    request,
    redirect,
    url_for)

from app.extensions import db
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

@tasks_bp.route("/crear", methods=["GET", "POST"])
def crear():

    if request.method == "POST":

        titulo = request.form.get("titulo")

        nueva_tarea = Task(title=titulo)

        db.session.add(nueva_tarea)

        db.session.commit()

        return redirect(url_for("tasks.index"))

    return render_template("crear.html")
