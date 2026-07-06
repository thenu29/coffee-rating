from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Database create
conn = sqlite3.connect("coffee.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS coffees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    votes INTEGER
)
""")

# First time only insert pannum
cursor.execute("SELECT COUNT(*) FROM coffees")
count = cursor.fetchone()[0]

if count == 0:
    coffees = [
        ("Espresso", 0),
        ("Cappuccino", 0),
        ("Latte", 0),
        ("Mocha", 0),
        ("Cold Brew", 0)
    ]

    cursor.executemany(
        "INSERT INTO coffees (name, votes) VALUES (?, ?)",
        coffees
    )

conn.commit()
conn.close()


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        coffee_id = request.form["coffee_id"]

        conn = sqlite3.connect("coffee.db")
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE coffees SET votes = votes + 1 WHERE id=?",
            (coffee_id,)
        )

        conn.commit()
        conn.close()

    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM coffees")
    coffees = cursor.fetchall()

    conn.close()

    return render_template("index.html", coffees=coffees)


if __name__ == "__main__":
    app.run(debug=True)