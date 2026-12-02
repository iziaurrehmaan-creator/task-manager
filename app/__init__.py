import os
from flask import Flask, jsonify
from . import db, auth, tasks, dashboard


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev-secret-change-me"),
        DATABASE=os.environ.get(
            "DATABASE_PATH", os.path.join(app.instance_path, "tasks.sqlite")
        ),
        APP_VERSION=os.environ.get("APP_VERSION", "1.0.0"),
    )
    if test_config:
        app.config.update(test_config)

    os.makedirs(os.path.dirname(app.config["DATABASE"]) or ".", exist_ok=True)

    db.init_app(app)
    app.register_blueprint(auth.bp)
    app.register_blueprint(tasks.bp)
    app.register_blueprint(dashboard.bp)

    @app.route("/health")
    def health():
        # Pipeline "Verification" stage yahi URL check karegi
        return jsonify(status="ok", version=app.config["APP_VERSION"])

    @app.context_processor
    def inject_version():
        return {"app_version": app.config["APP_VERSION"]}

    return app
