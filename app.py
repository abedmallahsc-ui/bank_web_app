from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
balance = 0
username = "Abed"
transactions = []
@app.route("/")
def home():
    return render_template("index.html",
        balance=balance,
        username=username,
        transactions=transactions
    )
@app.route("/deposit", methods=["POST"])
def deposit():
    global balance
    amount = int(request.form["amount"])
    balance += amount 
    transactions.append(f"deposit: +{amount}")
    return redirect(url_for("home"))
@app.route("/withdraw", methods=["POST"])
def withdraw():
    global balance
    amount = int(request.form["amount"])
    if amount <= balance:
        balance -= amount 
        transactions.append(f"withdrawal: -{amount}")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True, ssl_context=("127.0.0.1+1.pem", "127.0.0.1+1-key.pem"))
    
