from flask import Flask, redirect, request, render_template, url_for, flash
from config import Config
from extensions import db, login_manager


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from auth import auth_bp
    app.register_blueprint(auth_bp)

    from posts import posts_bp
    app.register_blueprint(posts_bp)
    

    @app.route("/")
    def home():
        return render_template("home.html")



    return app



if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True)