from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("unm")
    password = request.form.get("pwd")

    # if username == "riddhi123" and password == "2307":
    #     return render_template("welcome.html", name = username)


    valid_user = {
        "admin" : "123",
        "rajat" : "raj",
        "riddhi123" : "2307"
    }

    if username in valid_user and password == valid_user[username]:
        return render_template("welcome.html", name = username)
    
    else:
        return "invalid credintials"
    