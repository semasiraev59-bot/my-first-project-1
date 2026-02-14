from flask import Flask, render_template, request, redirect

app = Flask(__name__)

#Хронение данных в памяти.
data = []

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/abaut")
def abaut():
    return render_template("abaut.html")


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        course = int(request.form.get("course", 0))
        sport = int(request.form.get("sport", 0))
        book = int(request.form.get("book", 0))
        data.append({
        "course": course,
        "sport": sport,
        "book": book
        })
        return redirect("/stats")
    return render_template("add.html")


@app.route("/stats")
def stats():
    total_course = sum(item["course"] for
    item in data)
    total_sport = sum(item["sport"] for
    item in data)
    total_book = sum(item["book"] for
    item in data)
    return render_template(
        "stats.html",
        total_course=total_course,
        total_sport=total_sport,
        total_book=total_book
    )

if __name__ == "__main__":
    app.run(debug=True)

