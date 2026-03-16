from flask import Flask, render_template, request
from bmi_calculator import calculate_bmi
from recommendations import recommend_workout, recommend_diet

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    
    if request.method == "POST":

        age = request.form["age"]
        height = float(request.form["height"])
        weight = float(request.form["weight"])
        gender = request.form["gender"]
        goal = request.form["goal"]

        bmi = calculate_bmi(weight, height)

        workout = recommend_workout(goal)
        diet = recommend_diet(goal)

        return render_template(
            "result.html",
            age=age,
            gender=gender,
            bmi=bmi,
            workout=workout,
            diet=diet
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)