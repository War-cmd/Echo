from flask import Flask, redirect, request, render_template, url_for, flash
from config import Config
from extensions import db, login_manager


def create_app():

    app = Flask(__name__)


    @app.route("/")
    def home():
        return render_template("home.html")



    return app



if __name__ == "__main__":
    app = create_app()

    app.run(debug=True)