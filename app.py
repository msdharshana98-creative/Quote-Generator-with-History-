from flask import Flask, render_template, redirect, url_for, flash, session
import requests
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "quote_generator_secret_key"

DATABASE = "quotes.db"


# Connect to database
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS quote_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT UNIQUE NOT NULL,
            author TEXT NOT NULL,
            fetched_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    conn = get_db()

    history = conn.execute("""
        SELECT quote, author, fetched_at
        FROM quote_history
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    current_quote = session.get("current_quote")

    return render_template(
        "index.html",
        history=history,
        current_quote=current_quote
    )


# Generate random quote
@app.route("/generate", methods=["POST"])
def generate_quote():

    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=5
        )

        response.raise_for_status()

        data = response.json()

        quote_text = data["quote"]
        author = data["author"]

        fetched_at = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        session["current_quote"] = {
            "quote": quote_text,
            "author": author
        }

        conn = get_db()

        try:
            conn.execute("""
                INSERT INTO quote_history
                (quote, author, fetched_at)
                VALUES (?, ?, ?)
            """, (quote_text, author, fetched_at))

            conn.commit()

            flash("New quote generated and saved!", "success")

        except sqlite3.IntegrityError:
            flash("This quote already exists in history.", "warning")

        finally:
            conn.close()

    except requests.RequestException:
        flash(
            "Unable to fetch a quote right now. Please try again.",
            "error"
        )

    except (KeyError, ValueError):
        flash(
            "The quote service returned an invalid response.",
            "error"
        )

    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
