from flask import Flask, redirect, render_template, request, url_for


def create_app():
    app = Flask(__name__)
    tasks = []

    @app.get("/")
    def index():
        return render_template("index.html", tasks=tasks)

    @app.post("/tasks")
    def add_task():
        title = request.form.get("title", "").strip()
        if title:
            tasks.append(title)
        return redirect(url_for("index"))

    @app.post("/tasks/clear")
    def clear_tasks():
        for task in tasks:
            tasks.remove(task)
        return redirect(url_for("index"))

    return app
