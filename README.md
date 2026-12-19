# Quote-Generator-with-History-
A Python Flask-based Quote Generator that fetches random inspirational quotes using an API and stores quote history in an SQLite database.

Project Description

Quote Generator with History is a web application developed using Python Flask. It fetches random quotes from an external API, displays them on the website, and saves every quote in an SQLite database for future reference.

Features

- Fetch random quotes from an external API.
- Display quotes and their authors.
- Save quote history in an SQLite database.
- Display the latest 10 quotes in a history table.
- Prevent duplicate quotes from being saved.
- Show friendly error messages when the API fails.
- Responsive and user-friendly website design.

Technologies Used

- Python
- Flask
- HTML
- CSS
- SQLite
- Requests Library
- DummyJSON API

API Used

https://dummyjson.com/quotes/random

Project Structure

Quote-Generator-with-History/

- app.py
- requirements.txt
- README.md
- templates/
  - index.html
- static/
  - style.css

Installation and Setup

Step 1: Install Python

Download and install Python from:
https://www.python.org/

Step 2: Install Required Packages

Open the terminal and run:

pip install -r requirements.txt

Step 3: Run the Application

python app.py

Step 4: Open the Website

Open your browser and visit:

http://127.0.0.1:5000

Database

SQLite is used to store the quote text, author name, and fetched date and time.

Screenshot

The screenshot of the working application will be added here.

Expected Output

The application displays a random inspirational quote with its author. Every generated quote is stored in the database and displayed in the quote history table.

Conclusion

This project demonstrates the use of Python Flask, external APIs, SQLite database integration, and web development to create a simple and interactive Quote Generator with History application.

Author

Student Project
