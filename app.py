
from flask import Flask, render_template, request, redirect, url_for
from ai_service import generate_home_plan
from database import save_home_plan, get_home_plans, delete_home_plan

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    room_name = request.form.get("room_name")
    requirements = request.form.get("requirements")

    if not room_name or not requirements:
        return "Please enter room name and requirements."

    # Generate suggestions using Gemini AI
    ai_suggestions = generate_home_plan(room_name, requirements)

    # Save the plan in Supabase
    save_home_plan(room_name, requirements, ai_suggestions)

    return render_template(
        "result.html",
        room_name=room_name,
        requirements=requirements,
        suggestions=ai_suggestions
    )


@app.route("/history")
def history():
    plans = get_home_plans()
    return render_template("history.html", plans=plans)


@app.route("/delete/<int:plan_id>", methods=["POST"])
def delete(plan_id):
    delete_home_plan(plan_id)
    return redirect(url_for("history"))


if __name__ == "__main__":
    app.run(debug=True)
