
from flask import Flask, render_template, request, redirect
import random
import os
import datetime

app = Flask(__name__)

otp_code = ""

@app.route("/", methods=["GET","POST"])
def login():
    global otp_code

    if request.method == "POST":
        username = request.form["username"]
        otp_code = str(random.randint(1000,9999))
        print("Generated OTP:", otp_code)

        return redirect("/otp")

    return render_template("login.html")


@app.route("/otp", methods=["GET","POST"])
def otp():
    global otp_code

    if request.method == "POST":
        user_otp = request.form["otp"]

        if user_otp == otp_code:
            with open("login_history.txt","a") as f:
                f.write("Login Success - " + str(datetime.datetime.now()) + "\n")

            return redirect("/success")

    return render_template("otp.html")


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    port = int(os.environ.get("PORT",10000))
    app.run(host="0.0.0.0", port=port)
