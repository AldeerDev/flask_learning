from flask import Flask, request, render_template

from config import Config
from app.extensions import db


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    @app.route("/")
    def index():
        return "Bienvenido a mi gestor de tarea."

    @app.route("/crear", methods=["GET", "POST"])
    def crear():

        if request.method == "POST":

            titulo = request.form.get("titulo")

            return f"Recibido mediante POST: {titulo}"

        titulo = request.args.get("titulo")

        if titulo:
            return f"Recibido mediante GET: {titulo}"

        return render_template("crear.html")

    return app
