from flask import Flask


def create_app():

    app = Flask(__name__)

    @app.route("/")
    def index():
        return "Bienvenido a mi gestor de tarea."
        
    return app
