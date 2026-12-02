from flask import (Blueprint, abort, flash, g, redirect, render_template,
                   request, url_for)
from .auth import login_required
from .db import PRIORITIES, STATUSES, get_db

bp = Blueprint("tasks", __name__, url_prefix="/tasks")


def get_task(task_id):
    task = get_db().execute(
        "SELECT * FROM tasks WHERE id = ? AND user_id = ?", (task_id, g.user["id"])
    ).fetchone()
    if task is None:
        abort(404)
    return task


@bp.route("/")
@login_required
def list_tasks():
    status = request.args.get("status")
    query = "SELECT * FROM tasks WHERE user_id = ?"
    params = [g.user["id"]]
    if status in STATUSES:
        query += " AND status = ?"
        params.append(status)
    query += " ORDER BY id DESC"
    tasks = get_db().execute(query, params).fetchall()
    return render_template("tasks.html", tasks=tasks, statuses=STATUSES,
                           current=status)


@bp.route("/create", methods=("GET", "POST"))
@login_required
def create():
    if request.method == "POST":
        title = request.form["title"].strip()
        if not title:
            flash("Title zaroori hai.")
        else:
            db = get_db()
            db.execute(
                "INSERT INTO tasks (user_id, title, description, priority) "
                "VALUES (?, ?, ?, ?)",
                (g.user["id"], title, request.form.get("description", ""),
                 request.form.get("priority", "medium")),
            )
            db.commit()
            return redirect(url_for("tasks.list_tasks"))
    return render_template("task_form.html", task=None, priorities=PRIORITIES,
                           statuses=STATUSES)


@bp.route("/<int:task_id>/edit", methods=("GET", "POST"))
@login_required
def edit(task_id):
    task = get_task(task_id)
    if request.method == "POST":
        title = request.form["title"].strip()
        if not title:
            flash("Title zaroori hai.")
        else:
            db = get_db()
            db.execute(
                "UPDATE tasks SET title=?, description=?, status=?, priority=? "
                "WHERE id=?",
                (title, request.form.get("description", ""),
                 request.form.get("status", "todo"),
                 request.form.get("priority", "medium"), task_id),
            )
            db.commit()
            return redirect(url_for("tasks.list_tasks"))
    return render_template("task_form.html", task=task, priorities=PRIORITIES,
                           statuses=STATUSES)


@bp.route("/<int:task_id>/delete", methods=("POST",))
@login_required
def delete(task_id):
    get_task(task_id)
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    return redirect(url_for("tasks.list_tasks"))
