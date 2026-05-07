from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, FileField
from wtforms.validators import InputRequired, Length, Email, Optional, EqualTo




class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[InputRequired(), Length(min=3, max=30)])
    email = StringField("Email (optional)", validators=[Optional(), Email()])
    password = PasswordField("Password", validators=[InputRequired(), Length(min=6)])
    confirm_password = PasswordField("Confirm_Password", validators=[InputRequired(), EqualTo('password')])
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    username = StringField("User", validators=[InputRequired(), Length(min=3, max=30)])
    password = PasswordField("Password", validators=[InputRequired(), Length(min=6)])
    submit = SubmitField("Login")
    


class PostForm(FlaskForm):
    caption = StringField("Captions", validators=[Optional(), Length(min=3)])
    media = FileField("Media", validators=[Optional()])
    submit = SubmitField("Post")