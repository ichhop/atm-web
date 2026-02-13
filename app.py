from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ATM logic
class ATM:
    def __init__(self, pin, balance=0):
        self.pin = pin
        self.balance = balance

    def verify_pin(self, entered_pin):
        return self.pin == entered_pin

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False


atm = ATM(pin="1234", balance=1000)

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        entered_pin = request.form["pin"]
        if atm.verify_pin(entered_pin):
            return redirect(url_for("dashboard"))
        else:
            return "Wrong PIN ❌"
    return render_template("login.html")


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    message = ""
    if request.method == "POST":
        action = request.form["action"]
        amount = int(request.form["amount"])

        if action == "deposit":
            atm.deposit(amount)
            message = "Money deposited successfully"
        elif action == "withdraw":
            if atm.withdraw(amount):
                message = "Money withdrawn successfully"
            else:
                message = "Insufficient balance"

    return render_template(
        "dashboard.html",
        balance=atm.balance,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)
