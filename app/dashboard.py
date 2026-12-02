from flask import Blueprint, g, render_template
from .auth import login_required
from .db import PRIORITIES, STATUSES, get_db

bp = Blueprint("dashboard", __name__)


def get_stats(user_id):
    db = get_db()
    by_status = {s: 0 for s in STATUSES}
    by_priority = {p: 0 for p in PRIORITIES}
    for row in db.execute(
        "SELECT status, COUNT(*) c FROM tasks WHERE user_id=? GROUP BY status",
        (user_id,),
    ):
        by_status[row["status"]] = row["c"]
    for row in db.execute(
        "SELECT priority, COUNT(*) c FROM tasks WHERE user_id=? GROUP BY priority",
        (user_id,),
    ):
        by_priority[row["priority"]] = row["c"]
    return {"total": sum(by_status.values()), "by_status": by_status,
            "by_priority": by_priority}


@bp.route("/")
@login_required
def index():
    return render_template("dashboard.html", stats=get_stats(g.user["id"]))
