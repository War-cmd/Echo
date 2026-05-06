from flask import Blueprint, render_template, url_for, flash, redirect
from forms import RegisterForm, LoginForm
from extensions import db
from models import User
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user


auth_bp = Blueprint("auth", __name__)



@auth_bp.route("/register", methods=["POST", "GET"])
def register():
    if current_user.is_authenticated:
        flash("You are already Logged In!, Please LogOut to create a new account")
        return redirect(url_for('home'))
    
    form = RegisterForm()

    if form.validate_on_submit():
        if User.query.filter_by(username=form.username.data).first():
            flash("Username already exist!")
            return render_template("register.html", form=form)
        hashed_password = generate_password_hash(form.password.data)
        new_user = User(
            username = form.username.data,
            email = form.email.data or None,
            password_hash = hashed_password
        )
        db.session.add(new_user)
        db.session.commit()
        flash("Registration Successful!, You may Now login")
        return redirect(url_for('auth.login'))
        

    return render_template("register.html", form=form)



@auth_bp.route("/login", methods=["POST", "GET"])
def login():
    
    if current_user.is_authenticated:
        flash("You are already Logged In!, Please LogOut to Login with another account")
        return redirect(url_for('home'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password_hash, form.password.data):
            login_user(user)
            flash("Logged in Succesfully!!")
            return redirect(url_for('home'))
        else:
            flash("Invalid username or password")

    return render_template("login.html", form=form)


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.')
    return redirect(url_for('home'))