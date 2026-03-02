from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def user_form():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")

        return render_template(
            "form.html",
            name=name,
            email=email,
            submitted=True
        )

    return render_template("form.html", submitted=False)

if __name__ == "__main__":
    app.run(debug=True)
