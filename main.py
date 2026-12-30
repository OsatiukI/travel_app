from flask import Flask, render_template, request

app = Flask(__name__)

tours = [
    {
        "name": "Прогулянка старим містом",
        "city": "Львів",
        "description": "Екскурсія історичними вулицями Львова.",
        "price": 500,
        "date": "15.01.2027"
    },
    {
        "name": "Майстер-клас з гончарства",
        "city": "Київ",
        "description": "Створення власних керамічних виробів.",
        "price": 800,
        "date": "20.01.2027"
    },
    {
        "name": "Подорож до Карпат",
        "city": "Яремче",
        "description": "Знайомство з природою Карпат.",
        "price": 1200,
        "date": "25.01.2027"
    },
    {
        "name": "Майстер-клас з кулінарії",
        "city": "Одеса",
        "description": "Приготування традиційних українських страв.",
        "price": 700,
        "date": "30.01.2027"
    }
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tours")
def show_tours():
    return render_template("tours.html", tours=tours)


@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        tour = request.form.get("tour")
        people = request.form.get("people")
        return render_template(
            "booking.html",
            success=True,
            name=name,
            email=email,
            tour=tour,
            people=people,
            tours=tours
        )
    return render_template(
        "booking.html",
        success=False,
        tours=tours
    )


@app.route("/about")
def about():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)

