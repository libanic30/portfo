import os
from flask import Flask, render_template, url_for, request, redirect
import csv
import sys
# print(sys.executable)
# print("server.py imported")
app = Flask(__name__)
# print("PID= ", os.getpid())   get process ID.


@app.route("/")
def home():
    return render_template("index.html")


# @app.route("/index.html")
# def my_home():
#     return render_template("index.html")


# @app.route("/about.html")
@app.route("/about")
def about():
    return render_template("about.html")


# @app.route("/works.html")
@app.route("/works")
def works():
    return render_template("works.html")


# @app.route("/contact.html")
@app.route("/contact")
def contact():
    return render_template("contact.html")


# @app.route("/work.html")
@app.route("/work")
def work():
    return render_template("work.html")


@app.route("/thank_you")
def thank_you():
    return render_template("thank_you.html")


def write_to_file(data):
    with open("database.txt", mode='a') as database:
        email = data["email"]
        subject = data["subject"]
        message = data["message"]
        file = database.write(f"\n{email}\n,{subject}\n,{message}")


@app.route('/submit_form', methods=['POST'])
def submit_form():
    if request.method == "POST":
        try:
            print("ROUTE HIT")
            data = request.form.to_dict()
            print("DATA RECEIVED: ", data)
            write_to_csv(data)
            return redirect("/thank_you")
        except:
            return "did not save to database!"
    else:
        return "something went wrong. try again."


def write_to_csv(data):
    print("Function called")
    print(data)
    with open("database.csv", mode='a', newline="") as database2:
        csv_writer = csv.writer(database2, delimiter=",", quotechar='"', quoting=csv.QUOTE_MINIMAL)
        csv_writer.writerow([
            data["email"],
            data["subject"],
            data["message"]
        ])
        print("written to CSV")


# @app.route("/")
# def home():
#     print("Someone visited the site")
#     return "Hello"

# print((f"__name__= , {__name__}"))


if __name__ == "__main__":
    app.run(debug=True)

# $env:FLASK_APP="server.py"
# echo $env:FLASK_APP   *should return server.py
# flask run  *runs flask without debugging mode.
# flask --app server --debug run   *runs with debugging mode.
