from flask import Blueprint, render_template, redirect, request, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db
from forms import PostForm
from models import Post
from werkzeug.utils import secure_filename
import uuid, os


posts_bp = Blueprint("posts", __name__)


@posts_bp.route("/post", methods=["GET", "POST"])
@login_required
def post():

    form = PostForm()

    if form.validate_on_submit():
        caption = form.caption.data
        file = form.media.data
        filename = None

        if file:
            filename = f"{uuid.uuid4()}_{secure_filename(file.filename)}"
            upload_path = os.path.join("static", "uploads", filename)
            file.save(upload_path)  

        if filename is None and not caption.strip():
            flash("Atleast one thing should be added to make a valid post")
            return redirect(request.url)
        
        new_post = Post(
            caption = form.caption.data,
            media = f"uploads/{filename}" if filename else None,
            user_id = current_user.id
        )
        db.session.add(new_post)
        db.session.commit()
        flash("Post created Successfully")
        return redirect(url_for('home'))



    return render_template("posts.html", form=form)