from flask import Flask, send_file, request
import main

app = Flask(__name__)

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/style.css")
def styles():
    return send_file("style.css")

@app.route("/script.js")
def javascript():
    return send_file("script.js")

@app.get("/accounts")
def accounts():
    main.load_data()
    return main.namebal, 200, {"Cache-Control": "no-store"}


@app.post("/transaction")
def transaction():
    data = request.get_json()
    if not isinstance(data, dict):
        return {"error": "Invalid transaction"}, 400

    action = data.get("action")
    account = data.get("account")
    amount = data.get("amount")
    recipient = data.get("recipient")

    if type(amount) is not int or amount <= 0:
        return {"error": "Enter a positive whole dollar amount"}, 400
    if not isinstance(account, str):
        return {"error": "Choose an account"}, 400

    main.load_data()
    if action == "deposit":
        error = main.depositmoney(account, amount)
    elif action == "withdraw":
        error = main.withdrawmoney(account, amount)
    elif action == "transfer" and isinstance(recipient, str):
        error = main.transfersystem(account, recipient, amount)
    else:
        return {"error": "Invalid transaction"}, 400

    if error:
        return {"error": error}, 400
    return main.namebal


if __name__ == "__main__":
    app.run(port=5057, threaded=False)
